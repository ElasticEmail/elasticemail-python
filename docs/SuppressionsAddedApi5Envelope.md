# SuppressionsAddedApi5Envelope


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | [**Api5State**](Api5State.md) |  | 
**data** | [**SuppressionsAdded**](SuppressionsAdded.md) |  | 
**blockers** | [**List[Api5Blocker]**](Api5Blocker.md) |  | 
**next_steps** | [**List[Api5NextStep]**](Api5NextStep.md) |  | 
**agent_notes** | [**List[Api5AgentNote]**](Api5AgentNote.md) |  | 
**poll** | [**Api5Poll**](Api5Poll.md) |  | [optional] 
**page** | [**Api5Page**](Api5Page.md) |  | [optional] 
**locale** | **str** |  | 
**meta** | [**Api5Meta**](Api5Meta.md) |  | 

## Example

```python
from ElasticEmail.models.suppressions_added_api5_envelope import SuppressionsAddedApi5Envelope

# TODO update the JSON string below
json = "{}"
# create an instance of SuppressionsAddedApi5Envelope from a JSON string
suppressions_added_api5_envelope_instance = SuppressionsAddedApi5Envelope.from_json(json)
# print the JSON string representation of the object
print(SuppressionsAddedApi5Envelope.to_json())

# convert the object into a dict
suppressions_added_api5_envelope_dict = suppressions_added_api5_envelope_instance.to_dict()
# create an instance of SuppressionsAddedApi5Envelope from a dict
suppressions_added_api5_envelope_from_dict = SuppressionsAddedApi5Envelope.from_dict(suppressions_added_api5_envelope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


