# Werken met lokale variabelen

1. Maak een ``` .env ``` script
2. Schrijf je wachtwoord of API key op
3. Gebruik ``` loadenv() ``` in je script

### Voorbeeld .env
```
DB_HOST=server333.web-hosting.com
DB_USER=thijbvfc_FasterstDriver
```

### Voorbeeld python script
```
from dotenv import load_dotenv
import os

# Load environment
load_dotenv()

# Get DB credentials
db_user = os.getenv('DB_USER')

```