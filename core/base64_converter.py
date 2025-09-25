import base64
import os

def file_to_base64(input_filepath: str, output_filepath: str):
    """
    Reads a file, encodes its content to Base64, and writes the Base64 string to a .txt file.
    """
    try:
        with open(input_filepath, 'rb') as input_file:
            encoded_content = base64.b64encode(input_file.read())

        with open(output_filepath, 'w') as output_file:
            output_file.write(encoded_content.decode('utf-8'))
        print(f"Successfully encoded '{input_filepath}' to '{output_filepath}'")
    except FileNotFoundError:
        print(f"Error: Input file '{input_filepath}' not found.")
        raise
    except IOError as e:
        print(f"Error reading/writing file: {e}")
        raise
    except Exception as e:
        print(f"An unexpected error occurred during encoding: {e}")
        raise

def base64_to_file(input_filepath: str, output_filepath: str):
    """
    Reads a .txt file containing a Base64 string, decodes it, and writes the decoded content to a new file.
    """
    try:
        with open(input_filepath, 'r') as input_file:
            encoded_content = input_file.read()

        decoded_content = base64.b64decode(encoded_content)

        with open(output_filepath, 'wb') as output_file:
            output_file.write(decoded_content)
        print(f"Successfully decoded '{input_filepath}' to '{output_filepath}'")
    except FileNotFoundError:
        print(f"Error: Input file '{input_filepath}' not found.")
        raise
    except IOError as e:
        print(f"Error reading/writing file: {e}")
        raise
    except base64.binascii.Error:
        print(f"Error: Invalid Base64 string in '{input_filepath}'.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred during decoding: {e}")
        raise

if __name__ == '__main__':
    # Example Usage (for testing Phase 1 functionality)
    # Create a dummy file for testing
    dummy_file_path = r"D:\sw sss\software ssss\core\test_input.txt"
    encoded_output_path = r"D:\sw sss\software ssss\core\test_output.txt"
    decoded_output_path = r"D:\sw sss\software ssss\core\test_decoded.txt"

    with open(dummy_file_path, 'w') as f:
        f.write("Hello, this is a test file for Base64 conversion!")

    print(f"Created dummy file: {dummy_file_path}")

    # Test encoding
    try:
        file_to_base64(dummy_file_path, encoded_output_path)
    except Exception:
        pass

    # Test decoding
    try:
        base64_to_file(encoded_output_path, decoded_output_path)
    except Exception:
        pass

    # Clean up dummy files
    if os.path.exists(dummy_file_path):
        os.remove(dummy_file_path)
    if os.path.exists(encoded_output_path):
        os.remove(encoded_output_path)
    if os.path.exists(decoded_output_path):
        os.remove(decoded_output_path)
    print("Cleaned up dummy files.")