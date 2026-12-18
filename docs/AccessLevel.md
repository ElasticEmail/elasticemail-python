# AccessLevel

A permission an API key holds. Every v5 operation names the one it requires in x-access-level, and a key without it is refused with forbidden, naming the level. View levels allow reading a part of the account, Modify levels allow changing it (and do not include reading it). SendHttp allows sending email over the API, SendSmtp over SMTP (SMTP credentials only). ViewAccessTokens and ModifyAccessTokens allow reading and managing API keys and SMTP credentials, Security allows changing the account's password and security settings, Export allows exporting data to files. ModifyLanguage, ViewSupport, ModifySupport, ViewCustomFields, ModifySubscriptionAntiSpam and SendSMS are no longer checked by any operation; ViewDragDropEditor, ViewTemplateEditor, ViewHTMLEditor and ViewAITools are only checked by the dashboard.

## Enum

* `VIEWACCOUNT` (value: `'ViewAccount'`)

* `VIEWCONTACTS` (value: `'ViewContacts'`)

* `VIEWFORMS` (value: `'ViewForms'`)

* `VIEWTEMPLATES` (value: `'ViewTemplates'`)

* `VIEWCAMPAIGNS` (value: `'ViewCampaigns'`)

* `VIEWCHANNELS` (value: `'ViewChannels'`)

* `VIEWAUTOMATIONS` (value: `'ViewAutomations'`)

* `VIEWSURVEYS` (value: `'ViewSurveys'`)

* `VIEWSETTINGS` (value: `'ViewSettings'`)

* `VIEWBILLING` (value: `'ViewBilling'`)

* `VIEWSUBACCOUNTS` (value: `'ViewSubAccounts'`)

* `VIEWUSERS` (value: `'ViewUsers'`)

* `VIEWFILES` (value: `'ViewFiles'`)

* `VIEWREPORTS` (value: `'ViewReports'`)

* `MODIFYACCOUNT` (value: `'ModifyAccount'`)

* `MODIFYCONTACTS` (value: `'ModifyContacts'`)

* `MODIFYFORMS` (value: `'ModifyForms'`)

* `MODIFYTEMPLATES` (value: `'ModifyTemplates'`)

* `MODIFYCAMPAIGNS` (value: `'ModifyCampaigns'`)

* `MODIFYCHANNELS` (value: `'ModifyChannels'`)

* `MODIFYAUTOMATIONS` (value: `'ModifyAutomations'`)

* `MODIFYSURVEYS` (value: `'ModifySurveys'`)

* `MODIFYFILES` (value: `'ModifyFiles'`)

* `EXPORT` (value: `'Export'`)

* `SENDSMTP` (value: `'SendSmtp'`)

* `SENDSMS` (value: `'SendSMS'`)

* `MODIFYSETTINGS` (value: `'ModifySettings'`)

* `MODIFYBILLING` (value: `'ModifyBilling'`)

* `MODIFYPROFILE` (value: `'ModifyProfile'`)

* `MODIFYSUBACCOUNTS` (value: `'ModifySubAccounts'`)

* `MODIFYUSERS` (value: `'ModifyUsers'`)

* `SECURITY` (value: `'Security'`)

* `MODIFYLANGUAGE` (value: `'ModifyLanguage'`)

* `VIEWSUPPORT` (value: `'ViewSupport'`)

* `SENDHTTP` (value: `'SendHttp'`)

* `MODIFY2FAEMAIL` (value: `'Modify2FAEmail'`)

* `MODIFYSUPPORT` (value: `'ModifySupport'`)

* `VIEWCUSTOMFIELDS` (value: `'ViewCustomFields'`)

* `MODIFYCUSTOMFIELDS` (value: `'ModifyCustomFields'`)

* `MODIFYWEBNOTIFICATIONS` (value: `'ModifyWebNotifications'`)

* `EXTENDEDLOGS` (value: `'ExtendedLogs'`)

* `VERIFYEMAILS` (value: `'VerifyEmails'`)

* `MODIFY2FASMS` (value: `'Modify2FASms'`)

* `VIEWVERIFYEMAILS` (value: `'ViewVerifyEmails'`)

* `VIEWACCESSTOKENS` (value: `'ViewAccessTokens'`)

* `VIEWWEBNOTIFICATIONS` (value: `'ViewWebNotifications'`)

* `MODIFYLANDINGPAGES` (value: `'ModifyLandingPages'`)

* `VIEWLANDINGPAGES` (value: `'ViewLandingPages'`)

* `MODIFYSUPPRESSIONS` (value: `'ModifySuppressions'`)

* `VIEWSUPPRESSIONS` (value: `'ViewSuppressions'`)

* `VIEWDRAGDROPEDITOR` (value: `'ViewDragDropEditor'`)

* `VIEWTEMPLATEEDITOR` (value: `'ViewTemplateEditor'`)

* `VIEWAITOOLS` (value: `'ViewAITools'`)

* `MODIFYSUBSCRIPTIONANTISPAM` (value: `'ModifySubscriptionAntiSpam'`)

* `VIEWLANDINGPAGESCHECKOUT` (value: `'ViewLandingPagesCheckout'`)

* `MODIFYLANDINGPAGESCHECKOUT` (value: `'ModifyLandingPagesCheckout'`)

* `VIEWHTMLEDITOR` (value: `'ViewHTMLEditor'`)

* `MODIFYACCESSTOKENS` (value: `'ModifyAccessTokens'`)

* `VIEWPAIDNEWSLETTERS` (value: `'ViewPaidNewsletters'`)

* `MODIFYPAIDNEWSLETTERS` (value: `'ModifyPaidNewsletters'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


