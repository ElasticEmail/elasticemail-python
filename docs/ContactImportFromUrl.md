# ContactImportFromUrl

A file of contacts to download and import.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_url** | **str** | The http or https URL of a CSV file, or of a ZIP archive holding one. It must lead to a public internet address, not a private, loopback or other internal one. | 
**list_name** | **str** | The exact name of an existing list to add the contacts to. Leave out to add them to no list. | [optional] 
**encoding_name** | **str** | The file&#39;s text encoding, such as utf-8 or iso-8859-1; utf-8 when left out. | [optional] 

## Example

```python
from ElasticEmail.models.contact_import_from_url import ContactImportFromUrl

# TODO update the JSON string below
json = "{}"
# create an instance of ContactImportFromUrl from a JSON string
contact_import_from_url_instance = ContactImportFromUrl.from_json(json)
# print the JSON string representation of the object
print(ContactImportFromUrl.to_json())

# convert the object into a dict
contact_import_from_url_dict = contact_import_from_url_instance.to_dict()
# create an instance of ContactImportFromUrl from a dict
contact_import_from_url_from_dict = ContactImportFromUrl.from_dict(contact_import_from_url_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


