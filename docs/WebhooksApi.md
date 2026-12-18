# ElasticEmail.WebhooksApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**webhooks_by_webhookid_delete**](WebhooksApi.md#webhooks_by_webhookid_delete) | **DELETE** /webhooks/{webhookId} | Delete Webhook
[**webhooks_by_webhookid_get**](WebhooksApi.md#webhooks_by_webhookid_get) | **GET** /webhooks/{webhookId} | Load Webhook
[**webhooks_by_webhookid_patch**](WebhooksApi.md#webhooks_by_webhookid_patch) | **PATCH** /webhooks/{webhookId} | Update Webhook
[**webhooks_by_webhookid_secret_rotate_post**](WebhooksApi.md#webhooks_by_webhookid_secret_rotate_post) | **POST** /webhooks/{webhookId}/secret/rotate | Rotate Webhook Signing Secret
[**webhooks_get**](WebhooksApi.md#webhooks_get) | **GET** /webhooks | List Webhooks
[**webhooks_post**](WebhooksApi.md#webhooks_post) | **POST** /webhooks | Add Webhook


# **webhooks_by_webhookid_delete**
> Api5Envelope webhooks_by_webhookid_delete(webhook_id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete Webhook

Deletes a webhook. Notifications already queued for it may still be delivered. Required Access Level: ModifyWebNotifications

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api5_envelope import Api5Envelope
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
    api_instance = ElasticEmail.WebhooksApi(api_client)
    webhook_id = 'webhook_id_example' # str | Identifier of the webhook (a UUID), as returned when it was added.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete Webhook
        api_response = api_instance.webhooks_by_webhookid_delete(webhook_id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of WebhooksApi->webhooks_by_webhookid_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->webhooks_by_webhookid_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_id** | **str**| Identifier of the webhook (a UUID), as returned when it was added. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**Api5Envelope**](Api5Envelope.md)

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

# **webhooks_by_webhookid_get**
> WebhookDetailsApi5Envelope webhooks_by_webhookid_get(webhook_id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Load Webhook

Returns a webhook, including whether anything stops it from being notified. Its signing secret is never included. Required Access Level: ViewWebNotifications

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.webhook_details_api5_envelope import WebhookDetailsApi5Envelope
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
    api_instance = ElasticEmail.WebhooksApi(api_client)
    webhook_id = 'webhook_id_example' # str | Identifier of the webhook (a UUID), as returned when it was added.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Load Webhook
        api_response = api_instance.webhooks_by_webhookid_get(webhook_id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of WebhooksApi->webhooks_by_webhookid_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->webhooks_by_webhookid_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_id** | **str**| Identifier of the webhook (a UUID), as returned when it was added. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**WebhookDetailsApi5Envelope**](WebhookDetailsApi5Envelope.md)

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

# **webhooks_by_webhookid_patch**
> WebhookDetailsApi5Envelope webhooks_by_webhookid_patch(webhook_id, webhook_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Update Webhook

Changes a webhook. Only the fields in the body change: a field left out, or sent as null, keeps its current value, while false is a value and turns the setting off, so send only what should change. Events change one at a time the same way. A URL other than the current one is sent a test notification first, sent and signed the way the webhook sends, and saved only if it answers with a 2xx status; a signed webhook's endpoint already has the secret, so 401 and 403 are refused here. The current URL sent back unchanged is not tested again, so a webhook whose endpoint fails can still be disabled with the object read from Load Webhook. Signing and the delivery method cannot be changed: add a new webhook under a different URL for that, then delete this one. Required Access Level: ModifyWebNotifications

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.webhook_changes import WebhookChanges
from ElasticEmail.models.webhook_details_api5_envelope import WebhookDetailsApi5Envelope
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
    api_instance = ElasticEmail.WebhooksApi(api_client)
    webhook_id = 'webhook_id_example' # str | Identifier of the webhook (a UUID), as returned when it was added.
    webhook_changes = ElasticEmail.WebhookChanges() # WebhookChanges | Values to change
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Update Webhook
        api_response = api_instance.webhooks_by_webhookid_patch(webhook_id, webhook_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of WebhooksApi->webhooks_by_webhookid_patch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->webhooks_by_webhookid_patch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_id** | **str**| Identifier of the webhook (a UUID), as returned when it was added. | 
 **webhook_changes** | [**WebhookChanges**](WebhookChanges.md)| Values to change | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**WebhookDetailsApi5Envelope**](WebhookDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **webhooks_by_webhookid_secret_rotate_post**
> WebhookDetailsApi5Envelope webhooks_by_webhookid_secret_rotate_post(webhook_id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Rotate Webhook Signing Secret

Replaces the signing secret of a webhook added with signing, and returns the new secret in this response only. The previous secret is not kept, so update the endpoint promptly: a notification it rejects meanwhile is retried and signed with the new secret. Signatures are verified as Add Webhook describes. A webhook added without signing has no secret to rotate. Required Access Level: ModifyWebNotifications

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.webhook_details_api5_envelope import WebhookDetailsApi5Envelope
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
    api_instance = ElasticEmail.WebhooksApi(api_client)
    webhook_id = 'webhook_id_example' # str | Identifier of the webhook (a UUID), as returned when it was added.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Rotate Webhook Signing Secret
        api_response = api_instance.webhooks_by_webhookid_secret_rotate_post(webhook_id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of WebhooksApi->webhooks_by_webhookid_secret_rotate_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->webhooks_by_webhookid_secret_rotate_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_id** | **str**| Identifier of the webhook (a UUID), as returned when it was added. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**WebhookDetailsApi5Envelope**](WebhookDetailsApi5Envelope.md)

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

# **webhooks_get**
> WebhookDetailsListApi5Envelope webhooks_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Webhooks

Returns the account's webhooks. Signing secrets are never included. Required Access Level: ViewWebNotifications

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.webhook_details_list_api5_envelope import WebhookDetailsListApi5Envelope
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
    api_instance = ElasticEmail.WebhooksApi(api_client)
    limit = 50 # int | How many webhooks to return. (optional) (default to 50)
    offset = 0 # int | How many webhooks to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Webhooks
        api_response = api_instance.webhooks_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of WebhooksApi->webhooks_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->webhooks_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| How many webhooks to return. | [optional] [default to 50]
 **offset** | **int**| How many webhooks to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**WebhookDetailsListApi5Envelope**](WebhookDetailsListApi5Envelope.md)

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

# **webhooks_post**
> WebhookDetailsApi5Envelope webhooks_post(webhook_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Webhook

Adds a webhook. Elastic Email first sends the URL a test notification with sample data, the way the webhook will send, and adds the webhook only if the endpoint answers with a 2xx status; for a signed webhook 401 and 403 are accepted too, because the endpoint cannot know the secret yet. A signed webhook's secret is returned in this response and never again. Signing and the delivery method cannot be changed later. Notifications: one request per event, with flat string fields, in the query string (Get) or as a JSON object body (PostJson, Content-Type application/json). Fields: transaction, to, from, date, status (the event's name as in Events: Sent, Opened, Clicked, Unsubscribed, AbuseReport or Error), channel, account, category, subject, messageid; target for a click; ip, country, state, city and useragent for opens and clicks when known; postback and the message's custom postback headers when set. In a JSON body, to, from, channel, subject and messageid may be null. Answer any notification with a 2xx status; anything else is retried with backoff for up to 24 hours. PostJson and signed webhooks do not follow redirects. Verifying a signed request: it carries X-ElasticEmail-Timestamp (Unix seconds), X-ElasticEmail-Webhook-Id and X-ElasticEmail-Signature, a comma-separated list of v1=<hex> entries. Read the raw body before parsing it. Join with line feeds the timestamp, the method (GET or POST), the request target (path and query exactly as received, still URL-encoded) and the raw body (empty for GET): "{timestamp}\n{METHOD}\n{target}\n{body}". Compute HMAC-SHA256 over it, keyed with the UTF-8 bytes of the signing secret, as lowercase hex. Accept the request when any v1= entry matches in a constant-time comparison and the timestamp is within 5 minutes of your clock; otherwise answer 401, and the notification is retried. Every retry is signed again. Required Access Level: ModifyWebNotifications

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.webhook_details_api5_envelope import WebhookDetailsApi5Envelope
from ElasticEmail.models.webhook_to_add import WebhookToAdd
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
    api_instance = ElasticEmail.WebhooksApi(api_client)
    webhook_to_add = ElasticEmail.WebhookToAdd() # WebhookToAdd | Webhook to add
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Webhook
        api_response = api_instance.webhooks_post(webhook_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of WebhooksApi->webhooks_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WebhooksApi->webhooks_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **webhook_to_add** | [**WebhookToAdd**](WebhookToAdd.md)| Webhook to add | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**WebhookDetailsApi5Envelope**](WebhookDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

