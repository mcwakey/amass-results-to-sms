from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from decimal import Decimal
from datetime import date, datetime
from core.models import (
    SchoolInfo, Term, Classroom, Subject, Student, Mark, SMSConfig
)


class Command(BaseCommand):
    help = 'Populate database with sample data for testing'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create school info
        school, created = SchoolInfo.objects.get_or_create(
            name='Ghana Senior High School',
            defaults={
                'location': '123 Education Street, Accra, Ghana',
                'contact_phone': '+233 24 123 4567',
                'contact_email': 'info@ghanashs.edu.gh',
                'motto': 'Excellence in Education'
            }
        )
        if created:
            self.stdout.write(f'Created school: {school.name}')

        # Create terms
        term_data = [
            {'name': '1st Term', 'year': 2024, 'start_date': date(2024, 1, 15), 'end_date': date(2024, 4, 15)},
            {'name': '2nd Term', 'year': 2024, 'start_date': date(2024, 5, 1), 'end_date': date(2024, 8, 15)},
            {'name': '3rd Term', 'year': 2024, 'start_date': date(2024, 9, 1), 'end_date': date(2024, 12, 15)},
        ]
        
        terms = []
        for term_info in term_data:
            term, created = Term.objects.get_or_create(
                name=term_info['name'],
                year=term_info['year'],
                defaults=term_info
            )
            terms.append(term)
            if created:
                self.stdout.write(f'Created term: {term.name} {term.year}')

        # Create classrooms
        classroom_data = [
            {'name': 'Form 1A', 'description': 'Form 1 Class A'},
            {'name': 'Form 1B', 'description': 'Form 1 Class B'},
            {'name': 'Form 2A', 'description': 'Form 2 Class A'},
            {'name': 'Form 2B', 'description': 'Form 2 Class B'},
            {'name': 'Form 3A', 'description': 'Form 3 Class A'},
        ]
        
        classrooms = []
        for classroom_info in classroom_data:
            classroom, created = Classroom.objects.get_or_create(
                name=classroom_info['name'],
                defaults=classroom_info
            )
            classrooms.append(classroom)
            if created:
                self.stdout.write(f'Created classroom: {classroom.name}')

        # Create subjects
        subject_data = [
            {'name': 'Mathematics', 'short_code': 'MATH'},
            {'name': 'English Language', 'short_code': 'ENG'},
            {'name': 'Science', 'short_code': 'SCI'},
            {'name': 'Social Studies', 'short_code': 'SOC'},
            {'name': 'French', 'short_code': 'FRE'},
            {'name': 'Information Technology', 'short_code': 'ICT'},
            {'name': 'Physical Education', 'short_code': 'PE'},
            {'name': 'Religious Studies', 'short_code': 'REL'},
        ]
        
        subjects = []
        for subject_info in subject_data:
            subject, created = Subject.objects.get_or_create(
                short_code=subject_info['short_code'],
                defaults=subject_info
            )
            subjects.append(subject)
            if created:
                self.stdout.write(f'Created subject: {subject.name}')

        # Create students
        import random
        first_names = ['Kwame', 'Akosua', 'Kofi', 'Ama', 'Yaw', 'Efua', 'Kwaku', 'Abena', 'Kwesi', 'Adwoa']
        last_names = ['Asante', 'Osei', 'Mensah', 'Boateng', 'Agyei', 'Owusu', 'Yeboah', 'Appiah', 'Gyasi', 'Ampong']
        
        students = []
        for i, classroom in enumerate(classrooms):
            for j in range(20):  # 20 students per class
                index_number = f"GHS{i+1}{j+1:03d}"
                first_name = random.choice(first_names)
                last_name = random.choice(last_names)
                full_name = f"{first_name} {last_name}"
                
                student, created = Student.objects.get_or_create(
                    index_number=index_number,
                    defaults={
                        'full_name': full_name,
                        'guardian_name': f'{random.choice(first_names)} {random.choice(last_names)}',
                        'guardian_phone': f'+233 {random.randint(20, 59)} {random.randint(100, 999)} {random.randint(1000, 9999)}',
                        'classroom': classroom,
                    }
                )
                students.append(student)
                if created:
                    self.stdout.write(f'Created student: {student.full_name}')

        # Create marks for active term
        active_term = terms[0]  # First term
        mark_count = 0
        
        for student in students:
            for subject in subjects:
                # Generate random score between 40-95
                score = Decimal(str(random.randint(40, 95)))
                
                mark, created = Mark.objects.get_or_create(
                    student=student,
                    subject=subject,
                    term=active_term,
                    defaults={'score': score}
                )
                if created:
                    mark_count += 1

        self.stdout.write(f'Created {mark_count} marks')

        # Create SMS config
        sms_config, created = SMSConfig.objects.get_or_create(
            provider='Test SMS Provider',
            defaults={
                'api_key': 'test_api_key_12345',
                'base_url': 'https://api.test-sms.com/send',
                'sender_id': 'GhanaSHS',
                'is_active': True
            }
        )
        if created:
            self.stdout.write(f'Created SMS config: {sms_config.provider}')

        # Create superuser if not exists
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@ghanashs.edu.gh',
                password='admin123'
            )
            self.stdout.write('Created superuser: admin/admin123')

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created sample data:\n'
                f'- 1 School\n'
                f'- {len(terms)} Terms\n'
                f'- {len(classrooms)} Classrooms\n'
                f'- {len(subjects)} Subjects\n'
                f'- {len(students)} Students\n'
                f'- {mark_count} Marks\n'
                f'- 1 SMS Config\n'
                f'- 1 Superuser (admin/admin123)'
            )
        )
