# Working with local variables

1. Create an ``` .env ``` script
2. Write down your password or API key
3. Use ``` loadenv() ``` in your script

<br />

## Example .env

```
DB_HOST=localhost
DB_USER=mattiasfelix_DB_User
```
<br />

## Example python script

```
from dotenv import load_dotenv
import os

# Load environment
load_dotenv()

# Get DB credentials
db_user = os.getenv('DB_USER')

```