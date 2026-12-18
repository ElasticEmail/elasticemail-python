# ElasticEmail.EmailsApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**emails_by_messageid_view_get**](EmailsApi.md#emails_by_messageid_view_get) | **GET** /emails/{messageId}/view | View Email
[**emails_by_transactionid_status_get**](EmailsApi.md#emails_by_transactionid_status_get) | **GET** /emails/{transactionId}/status | Get Send Status
[**emails_merge_file_post**](EmailsApi.md#emails_merge_file_post) | **POST** /emails/merge-file | Send Email To A CSV File
[**emails_post**](EmailsApi.md#emails_post) | **POST** /emails | Send Bulk Email
[**emails_transactional_post**](EmailsApi.md#emails_transactional_post) | **POST** /emails/transactional | Send Transactional Email
[**emails_transactional_with_attachments_post**](EmailsApi.md#emails_transactional_with_attachments_post) | **POST** /emails/transactional/with-attachments | Send Transactional Email With Attachments
[**emails_with_attachments_post**](EmailsApi.md#emails_with_attachments_post) | **POST** /emails/with-attachments | Send Bulk Email With Attachments


# **emails_by_messageid_view_get**
> EmailMessageApi5Envelope emails_by_messageid_view_get(message_id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

View Email

Returns one sent email: its content, the files it carried and what happened to it. The content of older emails is no longer kept. Required Access Level: ViewReports

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_message_api5_envelope import EmailMessageApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    message_id = 'message_id_example' # str | The email's message id, as a single-recipient send or the status operation returns it.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # View Email
        api_response = api_instance.emails_by_messageid_view_get(message_id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EmailsApi->emails_by_messageid_view_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailsApi->emails_by_messageid_view_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **message_id** | **str**| The email&#39;s message id, as a single-recipient send or the status operation returns it. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailMessageApi5Envelope**](EmailMessageApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **emails_by_transactionid_status_get**
> EmailTransactionStatusApi5Envelope emails_by_transactionid_status_get(transaction_id, include_recipients=include_recipients, include_message_ids=include_message_ids, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get Send Status

Says what has happened to a send: how far it has got, how many emails were delivered, and which recipients were not delivered and why. While the send is still going, the response's poll says when to ask again. Required Access Level: ViewReports

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_transaction_status_api5_envelope import EmailTransactionStatusApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    transaction_id = 'transaction_id_example' # str | The TransactionId the send returned.
    include_recipients = False # bool | Whether to list the addresses behind each count. (optional) (default to False)
    include_message_ids = False # bool | Whether to list the message id of every email in the send. (optional) (default to False)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get Send Status
        api_response = api_instance.emails_by_transactionid_status_get(transaction_id, include_recipients=include_recipients, include_message_ids=include_message_ids, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EmailsApi->emails_by_transactionid_status_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailsApi->emails_by_transactionid_status_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **transaction_id** | **str**| The TransactionId the send returned. | 
 **include_recipients** | **bool**| Whether to list the addresses behind each count. | [optional] [default to False]
 **include_message_ids** | **bool**| Whether to list the message id of every email in the send. | [optional] [default to False]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailTransactionStatusApi5Envelope**](EmailTransactionStatusApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **emails_merge_file_post**
> EmailSendResultApi5Envelope emails_merge_file_post(message, files, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Send Email To A CSV File

Sends the email separately to each recipient listed in a CSV file sent with the request, each copy merged with the fields of the recipient's row. The CSV is the 'files' part whose file name the message gives as MergeFileName; any other files are attached. The response says the send was accepted; follow its poll to learn whether it was delivered. Send the request as multipart/form-data, not JSON: first a 'message' part holding the JSON metadata, then one 'files' part per file, carrying the file's raw bytes rather than base64. Required Access Level: SendHttp

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_send_result_api5_envelope import EmailSendResultApi5Envelope
from ElasticEmail.models.merge_file_email import MergeFileEmail
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    message = ElasticEmail.MergeFileEmail() # MergeFileEmail | 
    files = None # List[bytes] | The CSV of recipients, then any files to attach, one part per file, each with a file name.
    idempotency_key = '6f1c2a7e-3b4d-4e8f-9a1b-2c3d4e5f6a7b' # str | Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Send Email To A CSV File
        api_response = api_instance.emails_merge_file_post(message, files, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EmailsApi->emails_merge_file_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailsApi->emails_merge_file_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **message** | [**MergeFileEmail**](MergeFileEmail.md)|  | 
 **files** | **List[bytes]**| The CSV of recipients, then any files to attach, one part per file, each with a file name. | 
 **idempotency_key** | **str**| Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailSendResultApi5Envelope**](EmailSendResultApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **emails_post**
> EmailSendResultApi5Envelope emails_post(bulk_email, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Send Bulk Email

Sends the email separately to each recipient, each copy merged with that recipient's fields. The response says the send was accepted; follow its poll to learn whether it was delivered. To attach files sent with the request, use /emails/with-attachments, which takes the same message as multipart/form-data. Required Access Level: SendHttp

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.bulk_email import BulkEmail
from ElasticEmail.models.email_send_result_api5_envelope import EmailSendResultApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    bulk_email = ElasticEmail.BulkEmail() # BulkEmail | The email to send.
    idempotency_key = '6f1c2a7e-3b4d-4e8f-9a1b-2c3d4e5f6a7b' # str | Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Send Bulk Email
        api_response = api_instance.emails_post(bulk_email, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EmailsApi->emails_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailsApi->emails_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **bulk_email** | [**BulkEmail**](BulkEmail.md)| The email to send. | 
 **idempotency_key** | **str**| Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailSendResultApi5Envelope**](EmailSendResultApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **emails_transactional_post**
> EmailSendResultApi5Envelope emails_transactional_post(transactional_email, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Send Transactional Email

Sends one email to a few recipients who all see one another. The response says the send was accepted; follow its poll to learn whether it was delivered. To attach files sent with the request, use the operation at /emails/transactional/with-attachments, which takes the same message as multipart/form-data. Required Access Level: SendHttp

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_send_result_api5_envelope import EmailSendResultApi5Envelope
from ElasticEmail.models.transactional_email import TransactionalEmail
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    transactional_email = ElasticEmail.TransactionalEmail() # TransactionalEmail | The email to send.
    idempotency_key = '6f1c2a7e-3b4d-4e8f-9a1b-2c3d4e5f6a7b' # str | Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Send Transactional Email
        api_response = api_instance.emails_transactional_post(transactional_email, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EmailsApi->emails_transactional_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailsApi->emails_transactional_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **transactional_email** | [**TransactionalEmail**](TransactionalEmail.md)| The email to send. | 
 **idempotency_key** | **str**| Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailSendResultApi5Envelope**](EmailSendResultApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **emails_transactional_with_attachments_post**
> EmailSendResultApi5Envelope emails_transactional_with_attachments_post(message, attachments, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Send Transactional Email With Attachments

Sends one email to a few recipients who all see one another, with files attached. The response says the send was accepted; follow its poll to learn whether it was delivered. Without files to send, use /emails/transactional, which takes the same message as JSON. Send the request as multipart/form-data, not JSON: first a 'message' part holding the JSON metadata, then one 'attachments' part per file, carrying the file's raw bytes rather than base64. Required Access Level: SendHttp

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_send_result_api5_envelope import EmailSendResultApi5Envelope
from ElasticEmail.models.transactional_email import TransactionalEmail
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    message = ElasticEmail.TransactionalEmail() # TransactionalEmail | 
    attachments = None # List[bytes] | The files to attach, one part per file, each with a file name.
    idempotency_key = '6f1c2a7e-3b4d-4e8f-9a1b-2c3d4e5f6a7b' # str | Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Send Transactional Email With Attachments
        api_response = api_instance.emails_transactional_with_attachments_post(message, attachments, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EmailsApi->emails_transactional_with_attachments_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailsApi->emails_transactional_with_attachments_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **message** | [**TransactionalEmail**](TransactionalEmail.md)|  | 
 **attachments** | **List[bytes]**| The files to attach, one part per file, each with a file name. | 
 **idempotency_key** | **str**| Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailSendResultApi5Envelope**](EmailSendResultApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **emails_with_attachments_post**
> EmailSendResultApi5Envelope emails_with_attachments_post(message, attachments, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Send Bulk Email With Attachments

Sends the email separately to each recipient, each copy merged with that recipient's fields, with files attached. The response says the send was accepted; follow its poll to learn whether it was delivered. Without files to send, use /emails, which takes the same message as JSON. Send the request as multipart/form-data, not JSON: first a 'message' part holding the JSON metadata, then one 'attachments' part per file, carrying the file's raw bytes rather than base64. Required Access Level: SendHttp

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.bulk_email import BulkEmail
from ElasticEmail.models.email_send_result_api5_envelope import EmailSendResultApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.EmailsApi(api_client)
    message = ElasticEmail.BulkEmail() # BulkEmail | 
    attachments = None # List[bytes] | The files to attach, one part per file, each with a file name.
    idempotency_key = '6f1c2a7e-3b4d-4e8f-9a1b-2c3d4e5f6a7b' # str | Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Send Bulk Email With Attachments
        api_response = api_instance.emails_with_attachments_post(message, attachments, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of EmailsApi->emails_with_attachments_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailsApi->emails_with_attachments_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **message** | [**BulkEmail**](BulkEmail.md)|  | 
 **attachments** | **List[bytes]**| The files to attach, one part per file, each with a file name. | 
 **idempotency_key** | **str**| Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailSendResultApi5Envelope**](EmailSendResultApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

