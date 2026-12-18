# InboundAction

What is done with mail a route matches. ForwardToEmail: forward the email to Destination. NotifyViaHttp: post the parsed email (sender, recipients, subject, bodies, attachments) to Destination as a form. NotifyViaHttpRaw: post the unmodified MIME message to Destination with Content-Type message/rfc822, and the connecting server's IP address, the envelope sender and recipients and the HELO name in the X-Sender-Ip, X-Env-From, X-Env-To and X-Helo headers, for an endpoint that checks SPF, DKIM or DMARC itself. Stop: do nothing, and run no later route for this email.

## Enum

* `FORWARDTOEMAIL` (value: `'ForwardToEmail'`)

* `NOTIFYVIAHTTP` (value: `'NotifyViaHttp'`)

* `NOTIFYVIAHTTPRAW` (value: `'NotifyViaHttpRaw'`)

* `STOP` (value: `'Stop'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


