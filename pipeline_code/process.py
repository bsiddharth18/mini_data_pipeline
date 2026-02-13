def process_data(rows):

    processed = []

    for row in rows:

        marks = row["marks"]
        age = row["age"]

        # Grade
        if marks >= 90:
            grade = "A"
        elif marks >= 75:
            grade = "B"
        elif marks >= 50:
            grade = "C"
        else:
            grade = "D"

        # Age Group
        if age < 18:
            age_group = "Minor"
        elif age <= 25:
            age_group = "Young"
        else:
            age_group = "Adult"

        # Pass Flag
        passed = marks >= 40

        processed.append({
            "name": row["name"],
            "marks": marks,
            "age": age,
            "grade": grade,
            "age_group": age_group,
            "passed": passed
        })

    return processed
