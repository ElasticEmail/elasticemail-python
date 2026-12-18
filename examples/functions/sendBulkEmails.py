import os
import sys
import uuid
import ElasticEmail
from ElasticEmail.models.email_content import EmailContent
from ElasticEmail.models.email_body_part import EmailBodyPart
from ElasticEmail.models.email_body_type import EmailBodyType
from ElasticEmail.models.bulk_email_recipient import BulkEmailRecipient
from ElasticEmail.models.email_merge_field import EmailMergeField
from ElasticEmail.models.bulk_email import BulkEmail
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Send bulk emails
Example api call that sends bulk merge email.
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    bulk_email = BulkEmail(
        Recipients=[
            BulkEmailRecipient(
                Email="johnsmith@domain.com",
                Fields=[
                    EmailMergeField(Name="name", Value="John"),
                ],
            ),
        ],
        Content=EmailContent(
            Body=[
                EmailBodyPart(
                    ContentType=EmailBodyType("Html"),
                    Content="<strong>Hi {name}!<strong>",
                    Charset="utf-8",
                ),
                EmailBodyPart(
                    ContentType=EmailBodyType("PlainText"),
                    Content="Hi {name}!",
                    Charset="utf-8",
                ),
            ],
            From="myemail@domain.com",
            ReplyTo="myemail@domain.com",
            Subject="Example email",
        ),
    ) # BulkEmail | Email data

    # One key per send. Reuse it only to retry this send with the same data.
    idempotency_key = str(uuid.uuid4())


    try:
        # Send Bulk Emails
        api_response = api_instance.emails_post(bulk_email, idempotency_key=idempotency_key)
        pprint(api_response.data)
        print(f"TransactionID: {api_response.data.transaction_id}, Idempotency-Key: {idempotency_key}")
    except ElasticEmail.ApiException as e:
        print("Exception when calling EmailsApi->emails_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
