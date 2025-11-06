from pyscript import display, document

def general_weighted_average(event):
    # Clear previous sections
    for section in ['student_info', 'summary', 'output']:
        document.getElementById(section).innerHTML = ''

    # Subject names and weights
    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE']
    weights = (5, 3, 2, 1)

    # Get name inputs
    first = document.getElementById('first_name').value
    last = document.getElementById('last_name').value

    # Get subject grades
    grades = [
        float(document.getElementById('science').value),
        float(document.getElementById('math').value),
        float(document.getElementById('english').value),
        float(document.getElementById('filipino').value),
        float(document.getElementById('ict').value),
        float(document.getElementById('pe').value)
    ]

    # Compute weighted sum
    weighted_sum = (
        (grades[0] + grades[1] + grades[2]) * weights[0] +  # Science, Math, English
        grades[3] * weights[1] +  # Filipino
        grades[4] * weights[2] +  # ICT
        grades[5] * weights[3]    # PE
    )

    total_units = (weights[0] * 3) + weights[1] + weights[2] + weights[3]
    gwa = weighted_sum / total_units

    # Create summary
    summary = "\n".join(f"{subjects[i]}: {grades[i]:.0f}" for i in range(len(subjects)))

    # Display results
    display(f"Name: {first} {last}", target="student_info")
    display(summary, target="summary")
    display(f"Your General Weighted Average is {gwa:.2f}", target="output")