# TLS Manager - Immune System
import ssl

def create_tls_context():
    context = ssl.create_default_context()
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED
    return context

if __name__ == "__main__":
    ctx = create_tls_context()
    print("TLS context created")