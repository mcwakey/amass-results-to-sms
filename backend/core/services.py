import csv
import io
import json
import requests
from django.utils import timezone
from django.db import transaction
from decimal import Decimal
from collections import defaultdict
from .models import Student, Subject, Mark, Term, SMSConfig, SMSLog


class SMSService:
    @staticmethod
    def generate_report_sms(student, term):
        """Generate SMS report for a student in a specific term"""
        marks = Mark.objects.filter(student=student, term=term).select_related('subject')
        
        if not marks.exists():
            return None
        
        # Calculate average
        total_score = sum(float(mark.score) for mark in marks)
        average = total_score / len(marks)
        
        # Get class position
        position = SMSService.get_class_position(student, term)
        
        # Build message
        message_lines = [
            f"Results for {student.full_name}",
            f"Term: {term.name} {term.year}",
            f"Class: {student.classroom.name}",
            ""
        ]
        
        # Add subject scores
        for mark in marks.order_by('subject__name'):
            message_lines.append(f"{mark.subject.short_code}: {mark.score}")
        
        message_lines.extend([
            "",
            f"Average: {average:.1f}%",
            f"Position: {position}",
            "",
            "Thank you."
        ])
        
        return "\n".join(message_lines)
    
    @staticmethod
    def get_class_position(student, term):
        """Calculate class position for a student"""
        # Get all students in the same class
        classmates = Student.objects.filter(classroom=student.classroom)
        
        # Calculate averages for all students
        student_averages = []
        for classmate in classmates:
            marks = Mark.objects.filter(student=classmate, term=term)
            if marks.exists():
                total = sum(float(mark.score) for mark in marks)
                average = total / marks.count()
                student_averages.append((classmate.id, average))
        
        # Sort by average (descending)
        student_averages.sort(key=lambda x: x[1], reverse=True)
        
        # Find position (handle ties)
        position = 1
        for i, (student_id, avg) in enumerate(student_averages):
            if student_id == student.id:
                # Check for ties
                if i > 0 and student_averages[i-1][1] == avg:
                    # Find the position of the first student with this average
                    for j in range(i-1, -1, -1):
                        if student_averages[j][1] != avg:
                            position = j + 2
                            break
                    else:
                        position = 1
                else:
                    position = i + 1
                break
        
        total_students = len(student_averages)
        return f"{position}/{total_students}"
    
    @staticmethod
    def send_sms(phone_number, message):
        """Send SMS using configured provider"""
        config = SMSConfig.get_active_config()
        if not config:
            return {"success": False, "error": "No SMS configuration found"}
        
        try:
            # Format phone number(s) - handle multiple numbers or single number
            if isinstance(phone_number, list):
                msisdn = ', '.join(phone_number)
            else:
                msisdn = str(phone_number).strip()
                # Clean up phone number format
                if not msisdn.startswith('233') and msisdn.startswith('0'):
                    msisdn = '233' + msisdn[1:]
            
            # API payload matching the Nalo Solutions format
            payload = {
                'key': config.api_key,
                'msisdn': msisdn,
                'message': message,
                'sender_id': config.sender_id
            }
            
            headers = {
                'Content-Type': 'application/json',
                'auth_key': config.api_key  # Add auth_key header as required
            }
            
            response = requests.post(
                config.base_url, 
                json=payload,  # Send as JSON instead of form data
                headers=headers,
                timeout=30
            )
            
            # Handle response
            if response.status_code == 200:
                try:
                    response_data = response.json()
                    return {
                        "success": True,
                        "response": response_data,
                        "status_code": response.status_code
                    }
                except json.JSONDecodeError:
                    return {
                        "success": True,
                        "response": response.text,
                        "status_code": response.status_code
                    }
            else:
                response.raise_for_status()
                
        except requests.exceptions.RequestException as e:
            return {
                "success": False, 
                "error": str(e),
                "status_code": getattr(e.response, 'status_code', None) if hasattr(e, 'response') else None
            }
    
    @staticmethod
    def publish_results(classroom, term):
        """Publish results and send SMS to all students in a class"""
        students = Student.objects.filter(classroom=classroom)
        results = []
        
        for student in students:
            # Generate SMS message
            message = SMSService.generate_report_sms(student, term)
            if not message:
                results.append({
                    "student": student.full_name,
                    "status": "failed",
                    "error": "No marks found"
                })
                continue
            
            # Send SMS
            sms_result = SMSService.send_sms(student.guardian_phone, message)
            
            # Log SMS
            sms_log = SMSLog.objects.create(
                student=student,
                term=term,
                message=message,
                phone_number=student.guardian_phone,
                status='sent' if sms_result['success'] else 'failed',
                sent_at=timezone.now() if sms_result['success'] else None,
                response_data=sms_result
            )
            
            results.append({
                "student": student.full_name,
                "phone": student.guardian_phone,
                "status": sms_log.status,
                "message_preview": message[:50] + "..." if len(message) > 50 else message
            })
        
        return results


class CSVImportService:
    @staticmethod
    def import_marks_from_csv(csv_file, term):
        """Import marks from CSV file"""
        try:
            # Read CSV content
            content = csv_file.read().decode('utf-8')
            csv_reader = csv.DictReader(io.StringIO(content))
            
            results = {
                'success': 0,
                'errors': [],
                'total': 0
            }
            
            with transaction.atomic():
                for row_num, row in enumerate(csv_reader, start=2):
                    results['total'] += 1
                    
                    try:
                        # Validate required fields
                        required_fields = ['index_number', 'subject_code', 'score']
                        for field in required_fields:
                            if field not in row or not row[field].strip():
                                raise ValueError(f"Missing or empty field: {field}")
                        
                        index_number = row['index_number'].strip()
                        subject_code = row['subject_code'].strip()
                        score = float(row['score'].strip())
                        
                        # Validate score range
                        if not (0 <= score <= 100):
                            raise ValueError(f"Score must be between 0 and 100, got {score}")
                        
                        # Find student
                        try:
                            student = Student.objects.get(index_number=index_number)
                        except Student.DoesNotExist:
                            raise ValueError(f"Student with index number {index_number} not found")
                        
                        # Find subject
                        try:
                            subject = Subject.objects.get(short_code=subject_code)
                        except Subject.DoesNotExist:
                            raise ValueError(f"Subject with code {subject_code} not found")
                        
                        # Create or update mark
                        mark, created = Mark.objects.update_or_create(
                            student=student,
                            subject=subject,
                            term=term,
                            defaults={'score': Decimal(str(score))}
                        )
                        
                        results['success'] += 1
                        
                    except Exception as e:
                        results['errors'].append(f"Row {row_num}: {str(e)}")
            
            return results
            
        except Exception as e:
            return {
                'success': 0,
                'errors': [f"CSV parsing error: {str(e)}"],
                'total': 0
            }


class ClassPositionService:
    @staticmethod
    def calculate_positions(classroom, subject, term):
        """Calculate and update class positions for a specific class, subject, and term"""
        from .models import ClassPosition
        
        # Get all marks for the given classroom, subject, and term (only active students)
        marks = Mark.objects.filter(
            student__classroom=classroom,
            student__active=True,
            subject=subject,
            term=term
        ).select_related('student').order_by('-score', 'student__full_name')
        
        if not marks.exists():
            return
        
        # Clear existing positions for this combination
        ClassPosition.objects.filter(
            classroom=classroom,
            subject=subject,
            term=term
        ).delete()
        
        # Calculate positions
        positions = []
        current_position = 1
        total_students = marks.count()
        
        for i, mark in enumerate(marks):
            # Handle ties - students with same score get same position
            if i > 0 and marks[i-1].score != mark.score:
                current_position = i + 1
            
            position = ClassPosition(
                student=mark.student,
                subject=subject,
                term=term,
                classroom=classroom,
                position=current_position,
                total_students=total_students,
                score=mark.score
            )
            positions.append(position)
        
        # Bulk create positions
        ClassPosition.objects.bulk_create(positions)
        
        return len(positions)
    
    @staticmethod
    def recalculate_all_positions():
        """Recalculate all class positions"""
        from .models import Classroom, Subject, Term
        
        total_updated = 0
        for classroom in Classroom.objects.all():
            for subject in Subject.objects.all():
                for term in Term.objects.all():
                    count = ClassPositionService.calculate_positions(classroom, subject, term)
                    if count:
                        total_updated += count
        
        return total_updated
