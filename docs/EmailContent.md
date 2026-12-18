# EmailContent

What an email says and who it is from. Give a Body, a TemplateName, or both.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** | The sender, with an optional name, e.g. John Doe &lt;john@example.com&gt;. Its domain must be verified on the account. May be left out when TemplateName names a template that has a sender. | [optional] 
**reply_to** | **str** | Where replies go, with an optional name, e.g. Support &lt;support@example.com&gt;. | [optional] 
**subject** | **str** | The subject line. | [optional] 
**template_name** | **str** | Name of a template on the account to send. Body parts given as well replace the template&#39;s own. | [optional] 
**body** | [**List[EmailBodyPart]**](EmailBodyPart.md) | The body, at most one part of each type. | [optional] 
**merge** | [**List[EmailMergeField]**](EmailMergeField.md) | Merge fields shared by every recipient, used in the content as {name}. | [optional] 
**headers** | [**List[EmailHeader]**](EmailHeader.md) | Custom email headers. | [optional] 
**postback** | **str** | Value returned in the email&#39;s delivery notifications, to tie them to this send. | [optional] 
**envelope_from** | **str** | The envelope (return-path) sender, with an optional name, when it should differ from From. | [optional] 
**attach_files** | **List[str]** | Names of files already uploaded to the account, to attach. Files sent with the request itself go as parts of the operation that takes attachments, never here. | [optional] 
**utm** | [**EmailUtm**](EmailUtm.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.email_content import EmailContent

# TODO update the JSON string below
json = "{}"
# create an instance of EmailContent from a JSON string
email_content_instance = EmailContent.from_json(json)
# print the JSON string representation of the object
print(EmailContent.to_json())

# convert the object into a dict
email_content_dict = email_content_instance.to_dict()
# create an instance of EmailContent from a dict
email_content_from_dict = EmailContent.from_dict(email_content_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


