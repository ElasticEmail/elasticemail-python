# TemplateDetailsListApi5Envelope


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | [**Api5State**](Api5State.md) |  | 
**data** | [**List[TemplateDetails]**](TemplateDetails.md) |  | 
**blockers** | [**List[Api5Blocker]**](Api5Blocker.md) |  | 
**next_steps** | [**List[Api5NextStep]**](Api5NextStep.md) |  | 
**agent_notes** | [**List[Api5AgentNote]**](Api5AgentNote.md) |  | 
**poll** | [**Api5Poll**](Api5Poll.md) |  | [optional] 
**page** | [**Api5Page**](Api5Page.md) |  | [optional] 
**locale** | **str** |  | 
**meta** | [**Api5Meta**](Api5Meta.md) |  | 

## Example

```python
from ElasticEmail.models.template_details_list_api5_envelope import TemplateDetailsListApi5Envelope

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateDetailsListApi5Envelope from a JSON string
template_details_list_api5_envelope_instance = TemplateDetailsListApi5Envelope.from_json(json)
# print the JSON string representation of the object
print(TemplateDetailsListApi5Envelope.to_json())

# convert the object into a dict
template_details_list_api5_envelope_dict = template_details_list_api5_envelope_instance.to_dict()
# create an instance of TemplateDetailsListApi5Envelope from a dict
template_details_list_api5_envelope_from_dict = TemplateDetailsListApi5Envelope.from_dict(template_details_list_api5_envelope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


