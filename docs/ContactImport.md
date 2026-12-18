# ContactImport

A contact import that was accepted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_name** | **str** | The name of the file imported, for a file sent with the request. | [optional] 
**file_url** | **str** | The URL the file is downloaded from, for an import from a URL. | [optional] 
**list_name** | **str** | The list the contacts are added to, when one was given. | [optional] 

## Example

```python
from ElasticEmail.models.contact_import import ContactImport

# TODO update the JSON string below
json = "{}"
# create an instance of ContactImport from a JSON string
contact_import_instance = ContactImport.from_json(json)
# print the JSON string representation of the object
print(ContactImport.to_json())

# convert the object into a dict
contact_import_dict = contact_import_instance.to_dict()
# create an instance of ContactImport from a dict
contact_import_from_dict = ContactImport.from_dict(contact_import_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


