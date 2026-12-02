###
# Fetches and prints sender, recipient, subject, and body from email.txt
#
import emails

with open('email.txt', 'r', encoding='utf-8') as file:
    content = file.read()

print('Sender:', emails.email_sender(content))
print('Recipient:', emails.email_recipient(content))
print('Subject:', emails.email_subject(content))
print('Body:\n' + emails.email_body(content))
