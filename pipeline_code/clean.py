def clean_data(rows):

    cleaned = []

    for row in rows:

        try:
            # Clean name
            name = row["name"].strip()

            # Clean marks
            marks = row["marks"].strip()
            if marks == "":
                continue
            marks = int(marks)

            # Clean age
            age = row["age"].strip()
            if age == "":
                continue
            age = int(age)

            # Convert negative age to positive
            if age < 0:
                age = abs(age)

            cleaned.append({
                "name": name,
                "marks": marks,
                "age": age
            })

        except:
            continue

    return cleaned

