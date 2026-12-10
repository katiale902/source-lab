# Progressive hints

<details><summary>Rejected request</summary>A resolved Promise is not necessarily a successful HTTP response. Inspect response.ok and status.</details>
<details><summary>Unexpected payload</summary>Check that the JSON has the field the interface needs before displaying confirmation.</details>
<details><summary>Connection failure</summary>Compare the catch branch with what the user should see when no confirmation is received.</details>
<details><summary>Duplicate requests</summary>Observe what happens while awaiting the response. Guard the handler and disable the button until finally runs.</details>
