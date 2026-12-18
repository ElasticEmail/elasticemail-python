import os
import sys
import uuid
import ElasticEmail
from pprint import pprint
from pathlib import Path

configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

with ElasticEmail.ApiClient(configuration) as api_client:
    api_instance = ElasticEmail.EmailsApi(api_client)

    invoice_path = Path(__file__).with_name("invoice.pdf")
    if not invoice_path.exists():
        print(f"Attachment file not found: {invoice_path}. Skipping send.")
        raise SystemExit(0)

    with open(invoice_path, 'rb') as file:
        bin_data = file.read()

    transactional_email = ElasticEmail.TransactionalEmail(
        Recipients=ElasticEmail.TransactionalEmailRecipients(
            To=[
                "RECIPIENT@EMAIL.ADDRESS",
            ],
        ),
        Content=ElasticEmail.EmailContent(
            Body=[
                ElasticEmail.EmailBodyPart(
                    ContentType=ElasticEmail.EmailBodyType("Html"),
                    Content="<strong>Mail content.<strong>",
                    Charset="utf-8",
                ),
                ElasticEmail.EmailBodyPart(
                    ContentType=ElasticEmail.EmailBodyType("PlainText"),
                    Content="Mail content.",
                    Charset="utf-8",
                ),
            ],
            From="SENDER@EMAIL.ADDRESS",
            ReplyTo="SENDER@EMAIL.ADDRESS",
            Subject="Example transactional email with attachment",
        ),
    )

    # One key per send. Reuse it only to retry this send with the same data.
    idempotency_key = str(uuid.uuid4())

    try:
        api_response = api_instance.emails_transactional_with_attachments_post(transactional_email, [("Invoice.pdf", bin_data)], idempotency_key=idempotency_key)
        print("The response of EmailsApi->emails_transactional_with_attachments_post:\n")
        pprint(api_response.data)
        print(f"TransactionID: {api_response.data.transaction_id}, Idempotency-Key: {idempotency_key}")
    except ElasticEmail.ApiException as e:
        print("Exception when calling EmailsApi->emails_transactional_with_attachments_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
