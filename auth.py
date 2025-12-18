import os
from functools import wraps
from flask import request, jsonify, g
from jose import jwt
import jose.exceptions
from datetime import datetime, timedelta, timezone

SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        

        auth_header = request.headers.get('Authorization') or request.headers.get('authorization')
        
        if auth_header:
            parts = auth_header.split() 
            if len(parts) == 2:
                token = parts[1]
            else:
                 return jsonify({'message': 'Authorization header is malformed'}), 401

        if not token:
            return jsonify({'message': 'Token is missing!'}), 401

        try:
            data = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            current_user_id = data['sub']
            
        except jose.exceptions.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired'}), 401
        except jose.exceptions.JWTError:
            return jsonify({'message': 'Invalid token signature'}), 401
            

        return f(current_user_id, *args, **kwargs)
        
    return decorated

def encode_token(user_id):
    payload = {
        "exp": datetime.now(timezone.utc) + timedelta(hours=1),
        "iat": datetime.now(timezone.utc),
        "sub": str(user_id)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
    return token