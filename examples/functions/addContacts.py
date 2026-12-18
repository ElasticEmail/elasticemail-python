import os
import sys
import ElasticEmail
from ElasticEmail.models.contact_status import ContactStatus
from ElasticEmail.models.contact_to_add import ContactToAdd
from ElasticEmail.models.contacts_to_add import ContactsToAdd
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Add contacts
Example api call that adds new contacts.
Pass array with contact details to add up to 1000 contacts.
Specify list names in ListNames or add the contacts to no list.
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ContactsApi(api_client)
    contact_payload = [
        ContactToAdd(
            Email="johnsmith@domain.com",
            Status=ContactStatus("Active"),
            FirstName="John",
            LastName="Smith",
        ),
    ]  # [ContactToAdd]

    list_names = [
        "New list",
    ]  # [str] | Names of lists to which the uploaded contacts should be added to (optional)

    try:
        # Add Contact
        api_response = api_instance.contacts_post(ContactsToAdd(Contacts=contact_payload, ListNames=list_names))
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling ContactsApi->contacts_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
