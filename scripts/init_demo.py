from pathlib import Path
import secrets
root = Path(__file__).resolve().parents[1]
p = root / '.env'
if p.exists():
    print('Se conserva .env existente.')
else:
    with p.open('x', encoding='utf8') as f:
        f.write('DJANGO_SECRET_KEY=' + secrets.token_urlsafe(48) + '\nPOSTGRES_PASSWORD=' + secrets.token_urlsafe(32) + '\n')
    print('Credenciales locales generadas; no se imprimen valores.')
