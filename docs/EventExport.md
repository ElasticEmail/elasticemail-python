# EventExport

Reference to an event export that was accepted for asynchronous generation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Identifier used to retrieve the export status. | 
**download_url** | **str** | Direct URL to download the export after its status becomes Ready. | 

## Example

```python
from ElasticEmail.models.event_export import EventExport

# TODO update the JSON string below
json = "{}"
# create an instance of EventExport from a JSON string
event_export_instance = EventExport.from_json(json)
# print the JSON string representation of the object
print(EventExport.to_json())

# convert the object into a dict
event_export_dict = event_export_instance.to_dict()
# create an instance of EventExport from a dict
event_export_from_dict = EventExport.from_dict(event_export_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


