# EmailVerification

The outcome of verifying one email address.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account** | **str** | Local part of the verified address. | 
**domain** | **str** | Domain part of the verified address. | 
**email** | **str** | Full address that was verified. | 
**suggested_spelling** | **str** | Suggested correction when the address may contain a spelling mistake. | [optional] 
**disposable** | **bool** | Whether the address has a temporary domain. | 
**role** | **bool** | Whether the address is a role address, such as info@. | 
**reason** | **str** | Reasons contributing to the verification result. | 
**date_added** | **datetime** | UTC time at which the verification was recorded. | 
**result** | [**EmailVerificationStatus**](EmailVerificationStatus.md) |  | 
**predicted_score** | **float** | Predicted deliverability score. | 
**predicted_status** | [**EmailPredictedVerificationStatus**](EmailPredictedVerificationStatus.md) |  | 

## Example

```python
from ElasticEmail.models.email_verification import EmailVerification

# TODO update the JSON string below
json = "{}"
# create an instance of EmailVerification from a JSON string
email_verification_instance = EmailVerification.from_json(json)
# print the JSON string representation of the object
print(EmailVerification.to_json())

# convert the object into a dict
email_verification_dict = email_verification_instance.to_dict()
# create an instance of EmailVerification from a dict
email_verification_from_dict = EmailVerification.from_dict(email_verification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


