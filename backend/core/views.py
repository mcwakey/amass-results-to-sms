from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
import csv
import io
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import SchoolInfo, Term, Classroom, Subject, Student, Mark, SMSConfig, SMSLog
from .serializers import (
    SchoolInfoSerializer, TermSerializer, ClassroomSerializer, SubjectSerializer,
    StudentSerializer, StudentListSerializer, MarkSerializer, MarkEntrySerializer,
    SMSConfigSerializer, SMSLogSerializer, CSVImportSerializer, PublishResultsSerializer,
    ClassPositionSerializer
)
from .services import SMSService, CSVImportService, ClassPositionService


class CustomAuthToken(ObtainAuthToken):
    """Custom authentication token view"""
    permission_classes = [AllowAny]
    
    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')
        
        if username and password:
            user = authenticate(username=username, password=password)
            if user:
                token, created = Token.objects.get_or_create(user=user)
                return Response({
                    'token': token.key,
                    'user': {
                        'id': user.id,
                        'username': user.username,
                        'email': user.email,
                        'first_name': user.first_name,
                        'last_name': user.last_name,
                    }
                })
            else:
                return Response(
                    {'error': 'Invalid credentials'}, 
                    status=status.HTTP_401_UNAUTHORIZED
                )
        return Response(
            {'error': 'Username and password required'}, 
            status=status.HTTP_400_BAD_REQUEST
        )


class LogoutView(APIView):
    """Logout view to invalidate token"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        try:
            request.user.auth_token.delete()
            return Response({'message': 'Successfully logged out'})
        except:
            return Response({'error': 'Error logging out'}, status=status.HTTP_400_BAD_REQUEST)


class SchoolInfoViewSet(viewsets.ModelViewSet):
    queryset = SchoolInfo.objects.all()
    serializer_class = SchoolInfoSerializer
    permission_classes = [IsAuthenticated]


class TermViewSet(viewsets.ModelViewSet):
    queryset = Term.objects.all()
    serializer_class = TermSerializer
    permission_classes = [IsAuthenticated]


class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.all()
    serializer_class = ClassroomSerializer
    permission_classes = [IsAuthenticated]


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [IsAuthenticated]


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return StudentListSerializer
        return StudentSerializer
    
    def get_queryset(self):
        queryset = Student.objects.select_related('classroom')
        classroom = self.request.query_params.get('classroom', None)
        search = self.request.query_params.get('search', None)
        only_active = self.request.query_params.get('active', None)
        
        # For marks-related requests, filter only active students
        if only_active or 'marks' in self.request.path:
            queryset = queryset.filter(active=True)
        
        if classroom:
            queryset = queryset.filter(classroom=classroom)
        
        if search:
            queryset = queryset.filter(
                Q(full_name__icontains=search) |
                Q(index_number__icontains=search) |
                Q(guardian_name__icontains=search)
            )
        
        return queryset

    @action(detail=False, methods=['post'], parser_classes=[MultiPartParser, FormParser])
    def import_csv(self, request):
        """Import students from CSV file"""
        if 'file' not in request.FILES:
            return Response({'error': 'No file provided'}, status=400)
        
        file = request.FILES['file']
        
        # Validate file type
        if not file.name.endswith('.csv'):
            return Response({'error': 'File must be a CSV'}, status=400)
        
        try:
            # Read CSV file
            decoded_file = file.read().decode('utf-8')
            csv_data = csv.DictReader(io.StringIO(decoded_file))
            
            # Expected columns: first_name, last_name, index_number, classroom_id, guardian_phone
            required_columns = ['first_name', 'last_name', 'index_number', 'classroom_id', 'guardian_phone']
            
            # Check if all required columns are present
            if not all(col in csv_data.fieldnames for col in required_columns):
                return Response({
                    'error': f'Missing required columns. Expected: {", ".join(required_columns)}'
                }, status=400)
            
            created_students = []
            errors = []
            
            for row_num, row in enumerate(csv_data, start=2):  # Start at 2 for header
                try:
                    # Validate classroom exists
                    try:
                        classroom = Classroom.objects.get(id=int(row['classroom_id']))
                    except (Classroom.DoesNotExist, ValueError):
                        errors.append(f'Row {row_num}: Invalid classroom_id "{row["classroom_id"]}"')
                        continue
                    
                    # Check if student with index_number already exists
                    if Student.objects.filter(index_number=row['index_number']).exists():
                        errors.append(f'Row {row_num}: Student with index number "{row["index_number"]}" already exists')
                        continue
                    
                    # Create student
                    student = Student.objects.create(
                        first_name=row['first_name'].strip(),
                        last_name=row['last_name'].strip(),
                        index_number=row['index_number'].strip(),
                        classroom=classroom,
                        guardian_phone=row['guardian_phone'].strip(),
                        active=True  # Default to active
                    )
                    
                    created_students.append(student)
                    
                except Exception as e:
                    errors.append(f'Row {row_num}: {str(e)}')
            
            return Response({
                'success': True,
                'created_count': len(created_students),
                'errors': errors,
                'message': f'Successfully imported {len(created_students)} students'
            })
            
        except Exception as e:
            return Response({'error': f'Failed to process CSV: {str(e)}'}, status=400)


class MarkViewSet(viewsets.ModelViewSet):
    queryset = Mark.objects.all()
    serializer_class = MarkSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Mark.objects.select_related('student', 'subject', 'term')
        classroom = self.request.query_params.get('classroom', None)
        subject = self.request.query_params.get('subject', None)
        term = self.request.query_params.get('term', None)
        
        if classroom:
            queryset = queryset.filter(student__classroom=classroom)
        if subject:
            queryset = queryset.filter(subject=subject)
        if term:
            queryset = queryset.filter(term=term)
        
        return queryset
    
    @action(detail=False, methods=['post'])
    def manual_entry(self, request):
        """Manual marks entry endpoint"""
        marks_data = request.data.get('marks', [])
        
        if not marks_data:
            return Response(
                {'error': 'No marks data provided'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        results = {'success': 0, 'errors': []}
        affected_combinations = set()  # Track (classroom, subject, term) combinations
        
        for mark_data in marks_data:
            serializer = MarkEntrySerializer(data=mark_data)
            if serializer.is_valid():
                mark = serializer.save()
                results['success'] += 1
                
                # Track the combination for position calculation
                affected_combinations.add((
                    mark.student.classroom,
                    mark.subject,
                    mark.term
                ))
            else:
                results['errors'].append({
                    'data': mark_data,
                    'errors': serializer.errors
                })
        
        # Calculate positions for all affected combinations
        for classroom, subject, term in affected_combinations:
            ClassPositionService.calculate_positions(classroom, subject, term)
        
        return Response(results)
    
    @action(detail=False, methods=['get'])
    def students_with_marks(self, request):
        """Get students with their existing marks for a specific class, subject, and term"""
        classroom_id = request.query_params.get('classroom')
        subject_id = request.query_params.get('subject')
        term_id = request.query_params.get('term')
        
        if not all([classroom_id, subject_id, term_id]):
            return Response(
                {'error': 'classroom, subject, and term parameters are required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            classroom = get_object_or_404(Classroom, id=classroom_id)
            subject = get_object_or_404(Subject, id=subject_id)
            term = get_object_or_404(Term, id=term_id)
        except:
            return Response(
                {'error': 'Invalid classroom, subject, or term ID'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get active students in the classroom
        students = Student.objects.filter(
            classroom=classroom,
            active=True
        ).order_by('full_name')
        
        # Get existing marks for these students
        existing_marks = Mark.objects.filter(
            student__in=students,
            subject=subject,
            term=term
        ).select_related('student')
        
        # Create a dictionary of student_id -> score for quick lookup
        marks_dict = {mark.student.id: float(mark.score) for mark in existing_marks}
        
        # Build the response data
        students_data = []
        for student in students:
            students_data.append({
                'id': student.id,
                'full_name': student.full_name,
                'index_number': student.index_number,
                'classroom_name': student.classroom.name,
                'score': marks_dict.get(student.id, None)  # None if no mark exists
            })
        
        return Response({
            'classroom': {'id': classroom.id, 'name': classroom.name},
            'subject': {'id': subject.id, 'name': subject.name, 'short_code': subject.short_code},
            'term': {'id': term.id, 'name': term.name, 'year': term.year},
            'students': students_data
        })
    
    @action(detail=False, methods=['post'])
    def csv_import(self, request):
        """CSV import endpoint"""
        serializer = CSVImportSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        csv_file = serializer.validated_data['csv_file']
        term_id = serializer.validated_data['term_id']
        term = get_object_or_404(Term, id=term_id)
        
        results = CSVImportService.import_marks_from_csv(csv_file, term)
        
        # Calculate positions for all affected combinations after CSV import
        if results['success'] > 0:
            # Get all unique classroom-subject combinations that were affected
            from .models import Mark
            affected_marks = Mark.objects.filter(term=term).select_related('student__classroom', 'subject')
            affected_combinations = set()
            
            for mark in affected_marks:
                affected_combinations.add((
                    mark.student.classroom,
                    mark.subject,
                    term
                ))
            
            # Calculate positions for each combination
            for classroom, subject, term_obj in affected_combinations:
                ClassPositionService.calculate_positions(classroom, subject, term_obj)
        
        return Response(results)
    
    @action(detail=False, methods=['post'])
    def publish_results(self, request):
        """Publish results and send SMS"""
        serializer = PublishResultsSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        classroom_id = serializer.validated_data['classroom_id']
        term_id = serializer.validated_data['term_id']
        
        classroom = get_object_or_404(Classroom, id=classroom_id)
        term = get_object_or_404(Term, id=term_id)
        
        results = SMSService.publish_results(classroom, term)
        
        return Response({
            'message': f'Results published for {classroom.name} - {term.name}',
            'results': results
        })


class ClassPositionViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only viewset for class positions"""
    serializer_class = ClassPositionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        from .models import ClassPosition
        queryset = ClassPosition.objects.select_related('student', 'subject', 'term', 'classroom')
        
        classroom = self.request.query_params.get('classroom', None)
        subject = self.request.query_params.get('subject', None)
        term = self.request.query_params.get('term', None)
        
        if classroom:
            queryset = queryset.filter(classroom=classroom)
        if subject:
            queryset = queryset.filter(subject=subject)
        if term:
            queryset = queryset.filter(term=term)
        
        return queryset.order_by('position')


class SMSConfigViewSet(viewsets.ModelViewSet):
    queryset = SMSConfig.objects.all()
    serializer_class = SMSConfigSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=True, methods=['post'])
    def test_sms(self, request, pk=None):
        """Test SMS configuration"""
        config = self.get_object()
        test_phone = request.data.get('phone', '')
        test_message = request.data.get('message', 'Test message from Student SMS System')
        
        if not test_phone:
            return Response(
                {'error': 'Phone number is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Temporarily set this config as active for testing
        original_active = config.is_active
        config.is_active = True
        config.save()
        
        try:
            result = SMSService.send_sms(test_phone, test_message)
            return Response(result)
        finally:
            # Restore original active state
            config.is_active = original_active
            config.save()


class SMSLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SMSLog.objects.all()
    serializer_class = SMSLogSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = SMSLog.objects.select_related('student', 'term')
        student = self.request.query_params.get('student', None)
        term = self.request.query_params.get('term', None)
        status_filter = self.request.query_params.get('status', None)
        
        if student:
            queryset = queryset.filter(student=student)
        if term:
            queryset = queryset.filter(term=term)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        return queryset


class SampleCSVView(APIView):
    """View to download sample CSV files"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, sample_type='general'):
        import os
        from django.http import HttpResponse
        from django.conf import settings
        
        # Sample CSV content based on type
        sample_data = {
            'general': 'index_number,subject_code,score\nSTU001,ENG,85\nSTU002,ENG,78\nSTU003,ENG,92\nSTU001,MATH,88\nSTU002,MATH,74\nSTU003,MATH,95',
            'form1b': 'index_number,subject_code,score\nF1B001,ENG,82\nF1B002,ENG,75\nF1B003,ENG,89\nF1B004,ENG,91\nF1B001,MATH,85\nF1B002,MATH,78\nF1B003,MATH,92\nF1B004,MATH,87\nF1B001,SCI,88\nF1B002,SCI,83\nF1B003,SCI,94\nF1B004,SCI,89',
            'form2a': 'index_number,subject_code,score\nF2A001,ENG,88\nF2A002,ENG,82\nF2A003,ENG,95\nF2A004,ENG,79\nF2A001,MATH,91\nF2A002,MATH,85\nF2A003,MATH,93\nF2A004,MATH,76\nF2A001,SCI,87\nF2A002,SCI,89\nF2A003,SCI,96\nF2A004,SCI,81\nF2A001,SOC,84\nF2A002,SOC,86\nF2A003,SOC,92\nF2A004,SOC,78'
        }
        
        csv_content = sample_data.get(sample_type, sample_data['general'])
        
        response = HttpResponse(csv_content, content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="sample_marks_{sample_type}.csv"'
        
        return response
