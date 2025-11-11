import hashlib

def get_sha256_hash(data_string):
    """
    Calculates the SHA-256 hash of a string.
    """
    # Encode the string to bytes, as hash functions operate on bytes
    data_bytes = data_string.encode('utf-8')
    # Create a SHA-256 hash object
    sha256_hash = hashlib.sha256()
    # Update the hash object with the data
    sha256_hash.update(data_bytes)
    # Return the hexadecimal representation of the hash
    return sha256_hash.hexdigest()

# Example usage
text = "This is a sample string for hashing."
hashed_text = get_sha256_hash(text)
print(f"SHA-256 hash of '{text}': {hashed_text}")