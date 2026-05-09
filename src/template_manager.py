import os


def load_template(template_path):
    """
    Load email template from text file.
    """

    if not os.path.exists(template_path):
        raise FileNotFoundError(f"Template file not found: {template_path}")

    with open(template_path, "r", encoding="utf-8") as file:
        return file.read()



def personalize_template(template, user_data, reminder_data):
    """
    Replace placeholders with actual values.
    """

    return template.format(
        name=user_data["name"],
        reminder=reminder_data["message"],
        date=reminder_data["date"],
        department=user_data["department"]
    )