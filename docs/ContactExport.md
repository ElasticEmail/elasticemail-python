# ContactExport

A contact export that is being prepared.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The export&#39;s id, which its status operation takes. | 
**download_url** | **str** | Where to download the file once the export&#39;s status is Ready. | 

## Example

```python
from ElasticEmail.models.contact_export import ContactExport

# TODO update the JSON string below
json = "{}"
# create an instance of ContactExport from a JSON string
contact_export_instance = ContactExport.from_json(json)
# print the JSON string representation of the object
print(ContactExport.to_json())

# convert the object into a dict
contact_export_dict = contact_export_instance.to_dict()
# create an instance of ContactExport from a dict
contact_export_from_dict = ContactExport.from_dict(contact_export_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


