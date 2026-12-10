# Progressive hints

<details><summary>Persistence: hint 1</summary>Compare the storage keys used by the read and write operations.</details>
<details><summary>Persistence: hint 2</summary>A saved array cannot be recovered if the reader asks for a different key.</details>
<details><summary>Removal: hint 1</summary>After fixing the key mismatch, inspect storage immediately after removing a book.</details>
<details><summary>Removal: hint 2</summary>Updating an in-memory array and updating persistent storage are separate operations.</details>
<details><summary>Corruption: hint 1</summary>What is the difference between missing data and invalid data?</details>
<details><summary>Corruption: hint 2</summary>On a parse or validation failure, prevent writes until the user can recover the original value.</details>
