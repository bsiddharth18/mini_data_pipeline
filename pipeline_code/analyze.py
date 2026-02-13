def analyze_data(rows):

    total_students = len(rows)

    total_marks = 0
    pass_count = 0

    age_dist = {}
    grade_dist = {}

    for row in rows:

        # Marks Aggregation
        total_marks += row["marks"]

        # Pass Count
        if row["passed"]:
            pass_count += 1

        # Age Group Distribution
        age_group = row["age_group"]
        if age_group not in age_dist:
            age_dist[age_group] = 0
        age_dist[age_group] += 1

        # Grade Distribution
        grade = row["grade"]
        if grade not in grade_dist:
            grade_dist[grade] = 0
        grade_dist[grade] += 1

    avg_marks = total_marks / total_students if total_students else 0
    pass_percent = (pass_count / total_students) * 100 if total_students else 0

    return {
        "total_students": total_students,
        "average_marks": round(avg_marks, 2),
        "pass_percentage": round(pass_percent, 2),
        "age_distribution": age_dist,
        "grade_distribution": grade_dist
    }
