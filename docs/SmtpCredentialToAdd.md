# SmtpCredentialToAdd

An SMTP credential to create.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The SMTP username: a valid email address, at most 100 characters, that no credential anywhere on Elastic Email uses yet. | 
**expires_at** | **datetime** | When the credential stops working, in UTC; it must be in the future. Left out, it works until it is deleted. | [optional] 
**allowed_ip_ranges** | **List[str]** | IP addresses and ranges (single address, CIDR or a-b range) the credential can be used from. Left out or empty, it can be used from any address. | [optional] 

## Example

```python
from ElasticEmail.models.smtp_credential_to_add import SmtpCredentialToAdd

# TODO update the JSON string below
json = "{}"
# create an instance of SmtpCredentialToAdd from a JSON string
smtp_credential_to_add_instance = SmtpCredentialToAdd.from_json(json)
# print the JSON string representation of the object
print(SmtpCredentialToAdd.to_json())

# convert the object into a dict
smtp_credential_to_add_dict = smtp_credential_to_add_instance.to_dict()
# create an instance of SmtpCredentialToAdd from a dict
smtp_credential_to_add_from_dict = SmtpCredentialToAdd.from_dict(smtp_credential_to_add_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


