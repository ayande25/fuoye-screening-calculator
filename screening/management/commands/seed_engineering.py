from django.core.management.base import BaseCommand

from screening.models import (
    Faculty,
    Subject,
    Course,
    RequirementGroup,
    RequirementSubject,
)



ENGINEERING = [

    {
        "course": " Agricultural and Bio-resources Engineering",
        "cutoff": 58.90,
        "compulsory": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
        ],
        "alternatives": [
            "Further Mathematics",
            "Technical Drawing",
            "Building and Engineering Drawing",
            "Biology",
            "Agricultural Science",
        ],
    },


    {
        "course": "Civil Engineering",
        "cutoff": 66.25,
        "compulsory": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
        ],
        "alternatives": [
            "Further Mathematics",
            "Technical Drawing",
            "Building and Engineering Drawing",
            "Biology",
            "Agricultural Science",
        ],
    },


    {
        "course": "Computer Engineering",
        "cutoff": 65.90,
        "compulsory": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
        ],
        "alternatives": [
            "Further Mathematics",
            "Technical Drawing",
            "Building and Engineering Drawing",
            "Biology",
            "Agricultural Science",
        ],
    },


    {
        "course": "Electrical and Electronics Engineering",
        "cutoff": 66.00,
        "compulsory": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
        ],
        "alternatives": [
            "Further Mathematics",
            "Technical Drawing",
            "Building and Engineering Drawing",
            "Biology",
            "Agricultural Science",
        ],
    },


    {
        "course": "Mechanical Engineering",
        "cutoff": 66.40,
        "compulsory": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
        ],
        "alternatives": [
            "Further Mathematics",
            "Technical Drawing",
            "Building and Engineering Drawing",
            "Biology",
            "Agricultural Science",
        ],
    },


    {
        "course": "Mechatronics Engineering",
        "cutoff": 69.85,
        "compulsory": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
        ],
        "alternatives": [
            "Further Mathematics",
            "Technical Drawing",
            "Building and Engineering Drawing",
            "Biology",
            "Agricultural Science",
        ],
    },


    {
        "course": "Materials and Metallurgical Engineering",
        "cutoff": 59.45,
        "compulsory": [
            "English Language",
            "Mathematics",
            "Chemistry",
            "Physics",
        ],
        "alternatives": [
            "Further Mathematics",
            "Technical Drawing",
            "Building and Engineering Drawing",
            "Biology",
            "Agricultural Science",
        ],
    },

]




class Command(BaseCommand):

    help = "Seed Engineering courses"



    def handle(self, *args, **kwargs):


        faculty, _ = Faculty.objects.get_or_create(

            name="Engineering"

        )



        for item in ENGINEERING:


            course, _ = Course.objects.get_or_create(

                name=item["course"],

                defaults={

                    "faculty": faculty,

                    "last_cutoff": item["cutoff"],

                }

            )



            course.faculty = faculty

            course.last_cutoff = item["cutoff"]

            course.save()




            # Prevent duplicate requirements

            if course.requirement_groups.exists():


                self.stdout.write(

                    self.style.WARNING(

                        f"⚠ {item['course']} already has requirements. Skipped."

                    )

                )

                continue





            order = 1




            # COMPULSORY SUBJECTS

            for subject_name in item["compulsory"]:



                group = RequirementGroup.objects.create(

                    course=course,

                    name=subject_name,

                    group_type="COMPULSORY",

                    required_number=1,

                    order=order

                )



                subject, _ = Subject.objects.get_or_create(

                    name=subject_name

                )



                RequirementSubject.objects.create(

                    group=group,

                    subject=subject

                )



                order += 1






            # ALTERNATIVE SUBJECT GROUP


            alternative_group = RequirementGroup.objects.create(

                course=course,

                name="Choose one alternative subject",

                group_type="ALTERNATIVE",

                required_number=1,

                order=order

            )





            for subject_name in item["alternatives"]:



                subject, _ = Subject.objects.get_or_create(

                    name=subject_name

                )



                RequirementSubject.objects.create(

                    group=alternative_group,

                    subject=subject

                )






            self.stdout.write(

                self.style.SUCCESS(

                    f"✓ {item['course']} seeded successfully."

                )

            )




        self.stdout.write(

            self.style.SUCCESS(

                "Engineering Faculty completed successfully!"

            )

        )