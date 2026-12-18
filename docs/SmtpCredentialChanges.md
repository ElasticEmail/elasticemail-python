# SmtpCredentialChanges

Changes to an SMTP credential. Every field is optional: a field left out, or sent as null, keeps its current value. The password cannot be changed: create a new credential and delete this one.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New SMTP username, a valid email address no credential anywhere on Elastic Email uses yet. SMTP clients must be reconfigured with it. Left out or null keeps the current one. | [optional] 
**expires_at** | **datetime** | New expiry, in UTC, in the future. Left out or null keeps the current one; use RemoveExpiry to remove it. | [optional] 
**remove_expiry** | **bool** | True to remove the expiry, so the credential works until it is deleted. Cannot be combined with ExpiresAt. | [optional] 
**allowed_ip_ranges** | **List[str]** | IP addresses and ranges the credential can be used from from now on, replacing the current ones. An empty list lets it be used from any address; left out or null keeps the current ones. | [optional] 

## Example

```python
from ElasticEmail.models.smtp_credential_changes import SmtpCredentialChanges

# TODO update the JSON string below
json = "{}"
# create an instance of SmtpCredentialChanges from a JSON string
smtp_credential_changes_instance = SmtpCredentialChanges.from_json(json)
# print the JSON string representation of the object
print(SmtpCredentialChanges.to_json())

# convert the object into a dict
smtp_credential_changes_dict = smtp_credential_changes_instance.to_dict()
# create an instance of SmtpCredentialChanges from a dict
smtp_credential_changes_from_dict = SmtpCredentialChanges.from_dict(smtp_credential_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


