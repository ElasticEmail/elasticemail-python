# VerificationFileDownloadApi5Envelope


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | [**Api5State**](Api5State.md) |  | 
**data** | [**VerificationFileDownload**](VerificationFileDownload.md) |  | 
**blockers** | [**List[Api5Blocker]**](Api5Blocker.md) |  | 
**next_steps** | [**List[Api5NextStep]**](Api5NextStep.md) |  | 
**agent_notes** | [**List[Api5AgentNote]**](Api5AgentNote.md) |  | 
**poll** | [**Api5Poll**](Api5Poll.md) |  | [optional] 
**page** | [**Api5Page**](Api5Page.md) |  | [optional] 
**locale** | **str** |  | 
**meta** | [**Api5Meta**](Api5Meta.md) |  | 

## Example

```python
from ElasticEmail.models.verification_file_download_api5_envelope import VerificationFileDownloadApi5Envelope

# TODO update the JSON string below
json = "{}"
# create an instance of VerificationFileDownloadApi5Envelope from a JSON string
verification_file_download_api5_envelope_instance = VerificationFileDownloadApi5Envelope.from_json(json)
# print the JSON string representation of the object
print(VerificationFileDownloadApi5Envelope.to_json())

# convert the object into a dict
verification_file_download_api5_envelope_dict = verification_file_download_api5_envelope_instance.to_dict()
# create an instance of VerificationFileDownloadApi5Envelope from a dict
verification_file_download_api5_envelope_from_dict = VerificationFileDownloadApi5Envelope.from_dict(verification_file_download_api5_envelope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


