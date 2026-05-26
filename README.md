# Hashing Examples

This repository contains 5 regular files:

- `sample_file.txt`
- `sample_file_different_name.txt`
- `sample_file_no_last_period.txt`
- `shattered-1.pdf`
- `shattered-2.pdf`

Below are descriptions of the files and their relationships:

1. Files `sample_file.txt` and `sample_file_different_name.txt` have the same content but different names. These two files will have the same hash values.
2. File `sample_file_no_last_period.txt` has the same content as the previous two files but lacks the last period. This file will have different hash values compared to the first two files.  Despite the minor difference, the hash values will be radically different.
3. Files `shattered-1.pdf` and `shattered-2.pdf` are different files with different content.  Their historical importance is they demonstrate a collision in the SHA-1 hashing algorithm.  Notice the two files are different but not in a random way. You will also notice they have the same file size and look similar.

## Hashing Algorithms

The hashing algorithms used to compute the hash values for the files are:

- MD5
- SHA-1
- SHA-256
- SHA-512

Below are some facts about these hashing algorithms:

- **MD5**: It produces a 128-bit hash value. It is widely used but considered weak due to vulnerabilities that allow for collisions (where two different inputs produce the same hash).  It is primarily  used for checksums and data integrity verification, but not recommended for security purposes.  It is not FIPS compliant.
- **SHA-1**: It produces a 160-bit hash value. It is also considered weak due to vulnerabilities that allow for collisions.  It is not recommended for security purposes and is not FIPS compliant.  It once was FIPS compliant but is no longer considered secure.
- **SHA-256**: It produces a 256-bit hash value. It is considered secure and is widely used for cryptographic purposes.  It is FIPS compliant and is part of the SHA-2 family of hashing algorithms.
- **SHA-512**: It produces a 512-bit hash value. It is also considered secure and is widely used for cryptographic purposes.  It is FIPS compliant and is part of the SHA-2 family of hashing algorithms.

## Hash Values

Hash values are typically binary data, but they are often represented in hexadecimal format for readability.  Hexadecimal representation uses 16 characters (0-9 and A-F) to represent binary data.  Each hexadecimal character represents 4 bits of binary data, so the length of the hexadecimal string is four times the number of bytes in the hash value.

Hexademcial makes it easier for humand to compare hashes at a glance.  It is more difficult to compare two long binary strings.



## Computed Hashes (MD5 / SHA-1 / SHA-256 / SHA-512)

The following hashes were computed for each file in this repository.

| File | MD5 | SHA-1 | SHA-256 | SHA-512 |
| --- | --- | --- | --- | --- |
| `sample_file.txt` | `99abb860b16c69c9d0823f6e2908c610` | `777b402a1a44a497f430ba71105fb41bc787b4d2` | `b7428e5f6c2cea64575be44ccbcd07f8eded4ee9929bba3373dd7c9cf3b775f1` | `92e2ffc3ce947e28817246e35b9c76ec582ee0813d5f5ce19c6e89a5ae982ad85bd63ef7a2639f8b1ab6e9278d922290573a8c29c9ef17feaf8f7ecf4553b4d7` |
| `sample_file_different_name.txt` | `99abb860b16c69c9d0823f6e2908c610` | `777b402a1a44a497f430ba71105fb41bc787b4d2` | `b7428e5f6c2cea64575be44ccbcd07f8eded4ee9929bba3373dd7c9cf3b775f1` | `92e2ffc3ce947e28817246e35b9c76ec582ee0813d5f5ce19c6e89a5ae982ad85bd63ef7a2639f8b1ab6e9278d922290573a8c29c9ef17feaf8f7ecf4553b4d7` |
| `sample_file_no_last_period.txt` | `5fc31b8e12f82b84a09a3b53cb8eaba4` | `e11b0a53f3b9924c6aa5a97a636d03b6cf261c28` | `f1e706d12169501e029b98882ff86bd72c968efc035ae6574f3dfa98af60cd41` | `544d30384e23151bd79498cb3fd649db5f51320f2c06fde1ec4e09fa9e22b44eccb0be04b3a411198a4cc201998670f52ac39193338a77980862266e9f8ceec5` |
| `shattered-1.pdf` | `ee4aa52b139d925f8d8884402b0a750c` | `38762cf7f55934b34d179ae6a4c80cadccbb7f0a` | `2bb787a73e37352f92383abe7e2902936d1059ad9f1ba6daaa9c1e58ee6970d0` | `3c19b2cbcf72f7f5b252ea31677b8f2323d6119e49bcc0fb55931d00132385f1e749bb24cbd68c04ac826ae8421802825d3587fe185abf709669bb9693f6b416` |
| `shattered-2.pdf` | `ee4aa52b139d925f8d8884402b0a750c` | `38762cf7f55934b34d179ae6a4c80cadccbb7f0a` | `2bb787a73e37352f92383abe7e2902936d1059ad9f1ba6daaa9c1e58ee6970d0` | `3c19b2cbcf72f7f5b252ea31677b8f2323d6119e49bcc0fb55931d00132385f1e749bb24cbd68c04ac826ae8421802825d3587fe185abf709669bb9693f6b416` |

## Command Line Hashing Tools

To compute the hash values for the files, you can use command line tools such as `md5sum`, `sha1sum`, `sha256sum`, and `sha512sum`.  These tools are available on most Unix-like operating systems, including Linux and macOS.  For Windows, you can use PowerShell or third-party tools to compute hash values.  GitBash on Windows also provides linux-like command line tools, including the hashing tools mentioned above.

To compute the hash values for a file on Linux, you can use the following commands:

```bash
md5sum sample_file.txt
sha1sum sample_file.txt
sha256sum sample_file.txt
sha512sum sample_file.txt
```

To do this on MacOS, you can use the following commands:

```bash
md5 sample_file.txt
shasum -a 1 sample_file.txt
shasum -a 256 sample_file.txt
shasum -a 512 sample_file.txt
```

## Generating Hashes in Python

Python has a built-in library called `hashlib` that provides functions for generating hash values using various algorithms.  Below is an example of how to generate hash values for a file using Python:

```python
import hashlib

def compute_hashes(file_path):
    with open(file_path, 'rb') as f:
        file_data = f.read()
        
        md5_hash = hashlib.md5(file_data).hexdigest()
        sha1_hash = hashlib.sha1(file_data).hexdigest()
        sha256_hash = hashlib.sha256(file_data).hexdigest()
        sha512_hash = hashlib.sha512(file_data).hexdigest()
        
        return md5_hash, sha1_hash, sha256_hash, sha512_hash
```

The file `hashing_examples.py` in this repository contains a complete implementation of the above function.

```python
python3 hashing_examples.py sample_file.txt
```

This command should print the following output:

```bash

MD5: 99abb860b16c69c9d0823f6e2908c610
SHA-1: 777b402a1a44a497f430ba71105fb41bc787b4d2
SHA-256: b7428e5f6c2cea64575be44ccbcd07f8eded4ee9929bba3373dd7c9cf3b775f1
SHA-512: 92e2ffc3ce947e28817246e35b9c76ec582ee0813d5f5ce19c6e89a5ae982ad85bd63ef7a2639f8b1ab6e9278d922290573a8c29cef17feaf8f7ecf4553b4d7
```

Notice that `hexdigest()` is used to convert the binary hash value into a hexadecimal string for easier readability. 