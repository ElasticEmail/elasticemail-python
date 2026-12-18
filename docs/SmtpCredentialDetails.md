# SmtpCredentialDetails

An SMTP credential, without its password, which is returned only when the credential is created. An SMTP credential can only send email over SMTP.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The SMTP username, an email address, unique across Elastic Email. Used in the credential&#39;s path. | 
**created_at** | **datetime** | When the credential was created. | 
**last_used_at** | **datetime** | When the credential was last used, when it has been. | [optional] 
**expires_at** | **datetime** | When the credential stops working, when it was given an expiry. | [optional] 
**allowed_ip_ranges** | **List[str]** | IP addresses and ranges (single address, CIDR or a-b range) the credential can be used from. Empty when it can be used from any address. | 

## Example

```python
from ElasticEmail.models.smtp_credential_details import SmtpCredentialDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SmtpCredentialDetails from a JSON string
smtp_credential_details_instance = SmtpCredentialDetails.from_json(json)
# print the JSON string representation of the object
print(SmtpCredentialDetails.to_json())

# convert the object into a dict
smtp_credential_details_dict = smtp_credential_details_instance.to_dict()
# create an instance of SmtpCredentialDetails from a dict
smtp_credential_details_from_dict = SmtpCredentialDetails.from_dict(smtp_credential_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


