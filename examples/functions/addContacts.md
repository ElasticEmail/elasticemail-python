# Add Contacts

This guide will walk you through the process of adding new contacts to your account using the Python library. 

*Required Access Level: ModifyContacts*

## What's contact?
When using Elastic Email, you send emails to contacts – recipients who receive your emails. Contacts can be grouped by created segments or lists.

## Preparation
Install Python 3.

Install ElasticEmail library.

Eg. run in terminal `pip install ElasticEmail` to install from PyPi repository.

Create a new Python file `snippet.py` and open it in editor of your preference eg. PyCharm (https://www.jetbrains.com/pycharm/download/)

## Let's dig into the code

Put the below code to your file.

Load libraries using below code:

```python
import os
import sys
import ElasticEmail
from ElasticEmail.models.contact_status import ContactStatus
from ElasticEmail.models.contact_to_add import ContactToAdd
from ElasticEmail.models.contacts_to_add import ContactsToAdd
from pprint import pprint
```

Read your API key from the `ELASTICEMAIL_API_KEY` environment variable and stop with a clear message if it isn't set (remember to check a required access level).

Defining the host is optional and defaults to https://api.elasticemail.com/v5

```python
configuration = ElasticEmail.Configuration()
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key
```

Pass configuration to an api client and make it instance available under `api_client` name:
```
with ElasticEmail.ApiClient(configuration) as api_client:
```

Create an instance of ContactsApi that will be used to add contacts.

```python
    api_instance = ElasticEmail.ContactsApi(api_client)
```

Create an array with new contacts.

You can pass an array with up to 1000 contacts.

The `Email` field is mandatory, the rest is optional.

> Find out more by checking our API's documentation: https://elasticemail.com/developers/api-documentation/rest-api#operation/contactsPost


```python
    contact_payload = [
        ContactToAdd(
            Email="johnsmith@domain.com",
            Status=ContactStatus("Active"),
            FirstName="John",
            LastName="Smith",
        ),
    ]
```

Specify existing list names in `ListNames`, otherwise contacts will be added to no list.

```python
    list_names = [
        "New list",
    ]
```


Use try & except block to call `contacts_post` method from the API to add contacts: 

```python
    try:
        # Add Contact
        api_response = api_instance.contacts_post(ContactsToAdd(Contacts=contact_payload, ListNames=list_names))
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling ContactsApi->contacts_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```


## The whole code to copy and paste:

```python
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
```

## Run the code
Set your API key in the environment, then run the file:
```
export ELASTICEMAIL_API_KEY=...
python3 snippet.py
```
