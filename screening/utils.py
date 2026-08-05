from .constants import GRADE_POINTS



def calculate_screening_point(
        jamb_score,
        grades,
        sitting_point
):


    # Convert JAMB score to 60 points

    jamb_point = (
        jamb_score / 400
    ) * 60



    olevel_point = 0



    for grade in grades:


        if grade in GRADE_POINTS:

            olevel_point += GRADE_POINTS[grade]




    total = (

        jamb_point

        +

        olevel_point

        +

        sitting_point

    )



    return {

        "jamb_point": round(
            jamb_point,
            2
        ),


        "olevel_point": round(
            olevel_point,
            2
        ),


        "sitting_point": sitting_point,


        "total": round(
            total,
            2
        )

    }