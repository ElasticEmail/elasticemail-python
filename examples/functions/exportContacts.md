# Export Contacts

This guide will walk you through the process of exporting selected contacts to downloadable file using the Python library. 

*Required Access Level: Export*

## What's a contact?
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
from ElasticEmail.models.contact_export_file_format import ContactExportFileFormat
from ElasticEmail.models.contact_export_compression_format import ContactExportCompressionFormat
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

Create an instance of ContactsApi that will be used to create a file with exported contacts.

```python
    api_instance = ElasticEmail.ContactsApi(api_client)
```

Create options variables:
- fileFormat - specify format in which file should be created, options are: "Csv" "Xml" "Json".
- compressionFormat - "None" or "Zip"
- fileName - you can specify file name of your choice

Other options:
- to export only some contacts, call `contacts_export_by_rule_post` with a rule (eg. `Status = Engaged`) or `contacts_export_post` with an array of emails

> Find out more by checking our API's documentation: https://elasticemail.com/developers/api-documentation/rest-api#operation/contactsExportAllPost

```python
            file_format=ContactExportFileFormat("Csv"),
            compression_format=ContactExportCompressionFormat("None"),
            file_name="exported.csv",
```

Use try & except block to call `contacts_export_all_post` method from the API to export contacts: 

```python
    try:
        # Export Contacts
        api_response = api_instance.contacts_export_all_post(
            file_format=ContactExportFileFormat("Csv"),
            compression_format=ContactExportCompressionFormat("None"),
            file_name="exported.csv",
        )
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling ContactsApi->contacts_export_all_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```


## The whole code to copy and paste:

```python
import os
import sys
import ElasticEmail
from ElasticEmail.models.contact_export_file_format import ContactExportFileFormat
from ElasticEmail.models.contact_export_compression_format import ContactExportCompressionFormat
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Export contacts
Example api call that exports selected contacts to downloadable file.
Options:
fileFormat: "Csv" "Xml" "Json" – Format of the exported file
compressionFormat: "None" "Zip"
fileName=filename.txt – Name of your file including extension.
To export only some contacts, use contacts_export_by_rule_post (a rule such as "Status = Engaged")
or contacts_export_post (a list of emails).
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ContactsApi(api_client)

    try:
        # Export Contacts
        api_response = api_instance.contacts_export_all_post(
            file_format=ContactExportFileFormat("Csv"),
            compression_format=ContactExportCompressionFormat("None"),
            file_name="exported.csv",
        )
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling ContactsApi->contacts_export_all_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```

## Run the code
Set your API key in the environment, then run the file:
```
export ELASTICEMAIL_API_KEY=...
python3 snippet.py
```
