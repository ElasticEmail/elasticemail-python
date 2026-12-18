import os
import sys
import uuid
import ElasticEmail
from ElasticEmail.models.email_content import EmailContent
from ElasticEmail.models.email_body_part import EmailBodyPart
from ElasticEmail.models.email_body_type import EmailBodyType
from ElasticEmail.models.transactional_email_recipients import TransactionalEmailRecipients
from ElasticEmail.models.transactional_email import TransactionalEmail

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Send transactional emails
Example api call that sends transactional email.
Limit of 50 maximum recipients.
"""
# README:BEGIN quickstart
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    transactional_email = TransactionalEmail(
        Recipients=TransactionalEmailRecipients(
            To=[
                "johnsmith@domain.com",
            ],
        ),
        Content=EmailContent(
            Body=[
                EmailBodyPart(
                    ContentType=EmailBodyType("Html"),
                    Content="<strong>Mail content.<strong>",
                    Charset="utf-8",
                ),
                EmailBodyPart(
                    ContentType=EmailBodyType("PlainText"),
                    Content="Mail content.",
                    Charset="utf-8",
                ),
            ],
            From="myemail@domain.com",
            ReplyTo="myemail@domain.com",
            Subject="Example transactional email",
        ),
    ) # TransactionalEmail | Email data

    # One key per send. Reuse it only to retry this send with the same data.
    idempotency_key = str(uuid.uuid4())


    try:
        # Send Transactional Email
        api_response = api_instance.emails_transactional_post(transactional_email, idempotency_key=idempotency_key)
        print(f"Email sent. TransactionID: {api_response.data.transaction_id}")
        print(f"Idempotency-Key: {idempotency_key}")
    except ElasticEmail.ApiException as e:
        print("Exception when calling EmailsApi->emails_transactional_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
# README:END quickstart
