import os
import sys
import ElasticEmail
from ElasticEmail.models.contact_selection_by_emails import ContactSelectionByEmails

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Delete contacts
Example api call that deletes contacts in bulk, by a list of email addresses.
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ContactsApi(api_client)

    contact_selection = ContactSelectionByEmails(
        Emails=["johnsmith@domain.com"],
    )  # ContactSelectionByEmails | Up to 1000 email addresses.

    try:
        # Delete Contacts Bulk
        api_instance.contacts_delete_post(contact_selection)
        print("Contacts deleted.")
    except ElasticEmail.ApiException as e:
        print("Exception when calling ContactsApi->contacts_delete_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
