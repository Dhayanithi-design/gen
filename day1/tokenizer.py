
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")
tamil_hello = "\u0bb5\u0ba3\u0b95\u0bcd\u0b95\u0bae\u0bcd"

texts = {
    "English sentence": "Hello, how are you today?",
    "Long word": "unbeleivably",
    "Code": "for i in range(10): print(i)",
    "Tamil word": tamil_hello,
    "Tamil sentence": tamil_hello + "." + tamil_hello + " " + tamil_hello,
}

for label, t in texts.items():
    ids = enc.encode(t)
    pieces = [enc.decode_single_token_bytes(i) for i in ids]
    print(f"{label}: {len(t)} characters -> {len(ids)} tokens")
    print("   ids:", ids)
    print("   pieces:", pieces)
