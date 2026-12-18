# ContactExportStatusApi5Envelope


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | [**Api5State**](Api5State.md) |  | 
**data** | [**ContactExportStatus**](ContactExportStatus.md) |  | 
**blockers** | [**List[Api5Blocker]**](Api5Blocker.md) |  | 
**next_steps** | [**List[Api5NextStep]**](Api5NextStep.md) |  | 
**agent_notes** | [**List[Api5AgentNote]**](Api5AgentNote.md) |  | 
**poll** | [**Api5Poll**](Api5Poll.md) |  | [optional] 
**page** | [**Api5Page**](Api5Page.md) |  | [optional] 
**locale** | **str** |  | 
**meta** | [**Api5Meta**](Api5Meta.md) |  | 

## Example

```python
from ElasticEmail.models.contact_export_status_api5_envelope import ContactExportStatusApi5Envelope

# TODO update the JSON string below
json = "{}"
# create an instance of ContactExportStatusApi5Envelope from a JSON string
contact_export_status_api5_envelope_instance = ContactExportStatusApi5Envelope.from_json(json)
# print the JSON string representation of the object
print(ContactExportStatusApi5Envelope.to_json())

# convert the object into a dict
contact_export_status_api5_envelope_dict = contact_export_status_api5_envelope_instance.to_dict()
# create an instance of ContactExportStatusApi5Envelope from a dict
contact_export_status_api5_envelope_from_dict = ContactExportStatusApi5Envelope.from_dict(contact_export_status_api5_envelope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


