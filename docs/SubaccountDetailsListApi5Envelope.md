# SubaccountDetailsListApi5Envelope


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | [**Api5State**](Api5State.md) |  | 
**data** | [**List[SubaccountDetails]**](SubaccountDetails.md) |  | 
**blockers** | [**List[Api5Blocker]**](Api5Blocker.md) |  | 
**next_steps** | [**List[Api5NextStep]**](Api5NextStep.md) |  | 
**agent_notes** | [**List[Api5AgentNote]**](Api5AgentNote.md) |  | 
**poll** | [**Api5Poll**](Api5Poll.md) |  | [optional] 
**page** | [**Api5Page**](Api5Page.md) |  | [optional] 
**locale** | **str** |  | 
**meta** | [**Api5Meta**](Api5Meta.md) |  | 

## Example

```python
from ElasticEmail.models.subaccount_details_list_api5_envelope import SubaccountDetailsListApi5Envelope

# TODO update the JSON string below
json = "{}"
# create an instance of SubaccountDetailsListApi5Envelope from a JSON string
subaccount_details_list_api5_envelope_instance = SubaccountDetailsListApi5Envelope.from_json(json)
# print the JSON string representation of the object
print(SubaccountDetailsListApi5Envelope.to_json())

# convert the object into a dict
subaccount_details_list_api5_envelope_dict = subaccount_details_list_api5_envelope_instance.to_dict()
# create an instance of SubaccountDetailsListApi5Envelope from a dict
subaccount_details_list_api5_envelope_from_dict = SubaccountDetailsListApi5Envelope.from_dict(subaccount_details_list_api5_envelope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


