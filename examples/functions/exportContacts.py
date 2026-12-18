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
