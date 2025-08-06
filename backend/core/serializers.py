from rest_framework import serializers
from .models import SchoolInfo, Term, Classroom, Subject, Student, Mark, SMSConfig, SMSLog, ClassPosition


class TermSerializer(serializers.ModelSerializer):
    class Meta:
        model = Term
        fields = ['id', 'name', 'year', 'start_date', 'end_date']


class SchoolInfoSerializer(serializers.ModelSerializer):
    current_term = TermSerializer(read_only=True)
    current_term_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    
    class Meta:
        model = SchoolInfo
        fields = ['id', 'name', 'motto', 'location', 'contact_email', 'contact_phone', 
                 'current_term', 'current_term_id']


class ClassroomSerializer(serializers.ModelSerializer):
    student_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Classroom
        fields = ['id', 'name', 'description', 'active', 'student_count']
    
    def get_student_count(self, obj):
        return obj.students.count()


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['id', 'name', 'short_code', 'active']


class StudentSerializer(serializers.ModelSerializer):
    classroom_name = serializers.CharField(source='classroom.name', read_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'full_name', 'index_number', 'classroom', 'classroom_name',
                 'guardian_name', 'guardian_phone', 'active', 'created_at']


class StudentListSerializer(serializers.ModelSerializer):
    classroom_name = serializers.CharField(source='classroom.name', read_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'full_name', 'index_number', 'classroom_name', 'guardian_name', 'guardian_phone', 'active']


class MarkSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    student_index = serializers.CharField(source='student.index_number', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    subject_code = serializers.CharField(source='subject.short_code', read_only=True)
    term_name = serializers.CharField(source='term.name', read_only=True)
    
    class Meta:
        model = Mark
        fields = ['id', 'student', 'student_name', 'student_index', 'subject', 
                 'subject_name', 'subject_code', 'term', 'term_name', 'score', 
                 'created_at', 'updated_at']


class MarkEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Mark
        fields = ['student', 'subject', 'term', 'score']
        validators = []  # Disable unique constraint validation
    
    def create(self, validated_data):
        # Update or create mark
        mark, created = Mark.objects.update_or_create(
            student=validated_data['student'],
            subject=validated_data['subject'],
            term=validated_data['term'],
            defaults={'score': validated_data['score']}
        )
        return mark


class ClassPositionSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    student_index = serializers.CharField(source='student.index_number', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    subject_code = serializers.CharField(source='subject.short_code', read_only=True)
    term_name = serializers.CharField(source='term.name', read_only=True)
    classroom_name = serializers.CharField(source='classroom.name', read_only=True)
    
    class Meta:
        model = ClassPosition
        fields = ['id', 'student', 'student_name', 'student_index', 'subject', 
                 'subject_name', 'subject_code', 'term', 'term_name', 'classroom',
                 'classroom_name', 'position', 'total_students', 'score', 'created_at']


class SMSConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = SMSConfig
        fields = ['id', 'provider', 'api_key', 'sender_id', 'base_url', 'is_active']
        extra_kwargs = {
            'api_key': {'write_only': True}
        }


class SMSLogSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    term_name = serializers.CharField(source='term.name', read_only=True)
    
    class Meta:
        model = SMSLog
        fields = ['id', 'student', 'student_name', 'term', 'term_name', 
                 'message', 'phone_number', 'status', 'sent_at', 'created_at']


class CSVImportSerializer(serializers.Serializer):
    csv_file = serializers.FileField()
    term_id = serializers.IntegerField()
    
    def validate_csv_file(self, value):
        if not value.name.endswith('.csv'):
            raise serializers.ValidationError("File must be a CSV file.")
        return value
    
    def validate_term_id(self, value):
        if not Term.objects.filter(id=value).exists():
            raise serializers.ValidationError("Invalid term ID.")
        return value


class PublishResultsSerializer(serializers.Serializer):
    classroom_id = serializers.IntegerField()
    term_id = serializers.IntegerField()
    
    def validate_classroom_id(self, value):
        if not Classroom.objects.filter(id=value).exists():
            raise serializers.ValidationError("Invalid classroom ID.")
        return value
    
    def validate_term_id(self, value):
        if not Term.objects.filter(id=value).exists():
            raise serializers.ValidationError("Invalid term ID.")
        return value
