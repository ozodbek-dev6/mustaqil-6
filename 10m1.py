def add_email(inbox, sender, subject, body, date):
    email = {
        "sender": sender,
        "subject": subject,
        "body": body,
        "date": date
    }
    inbox.append(email)


def filter_by_sender(inbox, sender):
    result = []

    for email in inbox:
        if email["sender"].lower() == sender.lower():
            result.append(email)

    return result


def search_by_keyword(inbox, keyword):
    result = []

    if keyword == "":
        return result

    for email in inbox:
        if keyword.lower() in email["subject"].lower() or keyword.lower() in email["body"].lower():
            result.append(email)

    return result


inbox = []

sender = input("Jo'natuvchi: ")
subject = input("Mavzu: ")
body = input("Xabar: ")
date = input("Sana: ")

add_email(inbox, sender, subject, body, date)

sender = input("Jo'natuvchini qidiring: ")
print(filter_by_sender(inbox, sender))

keyword = input("Kalit so'zni kiriting: ")
print(search_by_keyword(inbox, keyword))