# EmailTransactionStatus

What has happened to a send so far.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **str** | The send&#39;s transaction id. | 
**progress** | [**EmailTransactionProgress**](EmailTransactionProgress.md) |  | 
**recipient_count** | **int** | How many recipients the send has. | 
**pending_count** | **int** | How many emails are still waiting to be sent or retried. | 
**delivered_count** | **int** | How many emails were delivered. | 
**failed_count** | **int** | How many emails were not delivered; Failed says which and why. | 
**opened_count** | **int** | How many delivered emails were opened. | 
**clicked_count** | **int** | How many delivered emails had a link clicked. | 
**unsubscribed_count** | **int** | How many recipients unsubscribed. | 
**abuse_report_count** | **int** | How many recipients reported the email as spam. | 
**failed** | [**List[EmailRecipientFailure]**](EmailRecipientFailure.md) | Every recipient that was not delivered, and why. Empty when there is none. | 
**recipients** | [**EmailTransactionRecipients**](EmailTransactionRecipients.md) |  | [optional] 
**message_ids** | **List[str]** | The message id of every email in the send, when includeMessageIds was asked for. | [optional] 

## Example

```python
from ElasticEmail.models.email_transaction_status import EmailTransactionStatus

# TODO update the JSON string below
json = "{}"
# create an instance of EmailTransactionStatus from a JSON string
email_transaction_status_instance = EmailTransactionStatus.from_json(json)
# print the JSON string representation of the object
print(EmailTransactionStatus.to_json())

# convert the object into a dict
email_transaction_status_dict = email_transaction_status_instance.to_dict()
# create an instance of EmailTransactionStatus from a dict
email_transaction_status_from_dict = EmailTransactionStatus.from_dict(email_transaction_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


