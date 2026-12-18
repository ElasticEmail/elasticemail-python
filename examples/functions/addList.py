import os
import sys
import ElasticEmail
from ElasticEmail.models.list_to_add import ListToAdd
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Add list
Example api call that creates a new contacts list.
Emails – An array of existing contact emails that should be added to this list. Leave empty for all contacts
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)

    list_to_add = ListToAdd(
        Name="Best contacts",
        AllowUnsubscribe=True,
        Emails=[
            "johnsmith@domain.com",
        ],
    )  # ListToAdd |

    try:
        api_response = api_instance.lists_post(list_to_add=list_to_add)
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling ListsApi->lists_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
