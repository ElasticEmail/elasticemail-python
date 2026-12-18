# NewSmtpCredential

An SMTP credential just created, with its password. The password is in this response only and can never be read again.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**password** | **str** | The SMTP password, used with Name as the SMTP username. Returned only in this response and never again: store it now. If it is lost, delete the credential and create a new one. | 
**smtp_credential** | [**SmtpCredentialDetails**](SmtpCredentialDetails.md) |  | 

## Example

```python
from ElasticEmail.models.new_smtp_credential import NewSmtpCredential

# TODO update the JSON string below
json = "{}"
# create an instance of NewSmtpCredential from a JSON string
new_smtp_credential_instance = NewSmtpCredential.from_json(json)
# print the JSON string representation of the object
print(NewSmtpCredential.to_json())

# convert the object into a dict
new_smtp_credential_dict = new_smtp_credential_instance.to_dict()
# create an instance of NewSmtpCredential from a dict
new_smtp_credential_from_dict = NewSmtpCredential.from_dict(new_smtp_credential_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


