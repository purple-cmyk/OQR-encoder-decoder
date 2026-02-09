# # import os
# # import cv2
# # import numpy as np

# # from Processing.qrcode import constants, main
# # from Processing.ImageModification import Modify_Image
# # from Processing.QRHelper import QR_Helper
# # from Processing.OQRGenerator import OQR_Generator


# # def folderGeneration(direcs):
# #     for direc in direcs:
# #         os.makedirs(direc, exist_ok=True)


# # def readValues(fileName):
# #     with open(fileName, "r") as f:
# #         data = f.readlines()
# #     return [x.rstrip("\n") for x in data]


# # # Far, Near, Very Near
# # def generateOQR(name, type, data3, data2, data1=None):
# #     fn_error = "H"
# #     n_error = "H"
# #     f_error = "L"

# #     oqr_generator = OQR_Generator()

# #     if type == "2":
# #         result = oqr_generator.generateOQR(
# #             name,
# #             type,
# #             [n_error, f_error],
# #             [data2, data3],
# #         )

# #     elif type == "3":
# #         result = oqr_generator.generateOQR(
# #             name,
# #             type,
# #             [fn_error, n_error, f_error],
# #             [data1, data2, data3],
# #         )

# #     else:
# #         raise ValueError("Invalid OQR type")

# #     if result is not None:
# #         color_img = np.array(result[0]).astype(np.uint8)
# #         color_img = cv2.cvtColor(color_img, cv2.COLOR_GRAY2BGR)

# #         output_path = f"{name}.png"
# #         cv2.imwrite(output_path, color_img)
# #         return output_path

# #     return None


# # # 🔑 Flask-facing wrapper
# # def encode(name, type, data3, data2, data1=None):
# #     return generateOQR(name, type, data3, data2, data1)


# # # Local testing only
# # if __name__ == "__main__":
# #     encode("Test3", "3", "3", "2", "1")
# #     encode("Test2", "2", "B", "A")
# # # import os
# # # import cv2
# # # import numpy as np

# # # from Processing.qrcode import constants, main
# # # from Processing.ImageModification import Modify_Image
# # # from Processing.QRHelper import QR_Helper
# # # from Processing.OQRGenerator import OQR_Generator


# # # def folderGeneration(direcs):
# # #     for direc in direcs:
# # #         os.makedirs(direc, exist_ok=True)


# # # def readValues(fileName):
# # #     with open(fileName, "r") as f:
# # #         data = f.readlines()
# # #     return [x.rstrip("\n") for x in data]


# # # # Far, Near, Very Near
# # # def generateOQR(name, qr_type, data3, data2, data1=None):
# # #     fn_error = "H"
# # #     n_error = "H"
# # #     f_error = "L"

# # #     oqr_generator = OQR_Generator()

# # #     if qr_type == "2":
# # #         result = oqr_generator.generateOQR(
# # #             name,
# # #             qr_type,
# # #             [n_error, f_error],
# # #             [data2, data3],
# # #         )

# # #     elif qr_type == "3":
# # #         if not data1:
# # #             raise ValueError("Very Near data required for Type 3")

# # #         result = oqr_generator.generateOQR(
# # #             name,
# # #             qr_type,
# # #             [fn_error, n_error, f_error],
# # #             [data1, data2, data3],
# # #         )

# # #     else:
# # #         raise ValueError("Invalid OQR type")

# # #     if result is None:
# # #         return None

# # #     result_array = np.array(result[0])
    
# # #     if result_array.dtype == object or result_array.dtype.kind in ('U', 'S', 'O'):
# # #         color_img = np.vectorize(lambda x: int(str(x).replace('V', '0').replace('X', '255')))(result_array).astype(np.uint8)
# # #     else:
# # #         color_img = result_array.astype(np.uint8)

# # #     color_img = cv2.cvtColor(color_img, cv2.COLOR_GRAY2BGR)

# # #     os.makedirs("static/generated", exist_ok=True)
# # #     output_path = f"static/generated/{name}.png"
# # #     cv2.imwrite(output_path, color_img)

# # #     # Also generate and save individual traditional QR images for each value
# # #     try:
# # #         qr_helper = QR_Helper()
# # #         os.makedirs("static/generated", exist_ok=True)
# # #         if qr_type == "2":
# # #             vals = [data2, data3]
# # #         else:
# # #             vals = [data1, data2, data3]

# # #         max_len = max(len(s) for s in vals)  # len() doesn't work on integers!
# # #         vals = [s.ljust(max_len) for s in vals]  # ljust() is a string method

# # #         for idx, val in enumerate(vals):
# # #             if not val:
# # #                 continue
# # #             try:
# # #                 qr = qr_helper.generateTraditionalQR(val, None, constants.ERROR_CORRECT_H)
# # #                 mat = qr_helper.convertQRToBinary(qr)
# # #                 qr_img = qr_helper.generateQRImage(mat).astype(np.uint8)
# # #                 qr_path = f"static/generated/{name}_qr{idx+1}.png"
# # #                 cv2.imwrite(qr_path, qr_img)
# # #             except Exception:
# # #                 pass
# # #     except Exception:
# # #         pass

# # #     return output_path


# # # # 🔑 Flask-facing wrapper
# # # def encode(name, qr_type, data3, data2, data1=None):
# # #     """
# # #     Encodes data into an OQR (Optimized QR) code.
    
# # #     Args:
# # #         name: Name for the generated QR code
# # #         qr_type: Type of QR code ("2" or "3")
# # #         data3: Third data field
# # #         data2: Second data field
# # #         data1: First data field (optional, None for Type 2)
    
# # #     Returns:
# # #         Path to the generated QR code image, or None if generation failed
# # #     """
# # #     return generateOQR(name, qr_type, data3, data2, data1)


# # # # Local testing only
# # # if __name__ == "__main__":
# # #     encode("Test3", "3", "3", "2", "1")
# # #     encode("Test2", "2", "B", "A")


# import os
# import cv2
# import numpy as np

# from Processing.qrcode import constants, main
# from Processing.ImageModification import Modify_Image
# from Processing.QRHelper import QR_Helper
# from Processing.OQRGenerator import OQR_Generator


# def folderGeneration(direcs):
#     for direc in direcs:
#         os.makedirs(direc, exist_ok=True)


# def readValues(fileName):
#     with open(fileName, "r") as f:
#         data = f.readlines()
#     return [x.rstrip("\n") for x in data]


# # Far, Near, Very Near
# def generateOQR(name, type, data3, data2, data1=None):
#     """
#     Generate Optical QR codes with multiple layers
    
#     Parameters for type "2": data2 (near), data3 (far)
#     Parameters for type "3": data1 (very near), data2 (near), data3 (far)
#     """
#     fn_error = "H"  # Very Near error correction
#     n_error = "H"   # Near error correction
#     f_error = "L"   # Far error correction

#     oqr_generator = OQR_Generator()

#     if type == "2":
#         # OQR_Generator expects: error levels, then data values
#         # Order: [near_error, far_error], [near_data, far_data]
#         result = oqr_generator.generateOQR(
#             name,
#             type,
#             [n_error, f_error],      # Error levels: near, far
#             [data2, data3],          # Data: near, far
#         )

#     elif type == "3":
#         # Order: [very_near_error, near_error, far_error], [very_near_data, near_data, far_data]
#         result = oqr_generator.generateOQR(
#             name,
#             type,
#             [fn_error, n_error, f_error],  # Error levels: very near, near, far
#             [data1, data2, data3],         # Data: very near, near, far
#         )

#     else:
#         raise ValueError("Invalid OQR type. Must be '2' or '3'")

#     if result is not None and len(result) > 0:
#         # Convert the result to a proper image format
#         color_img = np.array(result[0]).astype(np.uint8)
#         color_img = cv2.cvtColor(color_img, cv2.COLOR_GRAY2BGR)

#         output_path = f"{name}.png"
#         cv2.imwrite(output_path, color_img)
#         print(f"✓ OQR code saved to: {output_path}")
#         return output_path
#     else:
#         print(f"✗ Failed to generate OQR code for: {name}")
#         return None


# # 🔑 Flask-facing wrapper
# def encode(name, type, data3, data2, data1=None):
#     """
#     Wrapper function for encoding OQR codes
    
#     Args:
#         name: Output filename (without extension)
#         type: "2" for 2-layer or "3" for 3-layer OQR
#         data3: Far layer data
#         data2: Near layer data
#         data1: Very near layer data (only for type "3")
    
#     Returns:
#         Path to generated PNG file, or None if failed
#     """
#     return generateOQR(name, type, data3, data2, data1)


# # Local testing only
# if __name__ == "__main__":
#     print("Testing 3-layer OQR...")
#     result1 = encode("Test3", "3", "3", "2", "1")
#     print(f"Result: {result1}\n")
    
#     print("Testing 2-layer OQR...")
#     result2 = encode("Test2", "2", "B", "A")
#     print(f"Result: {result2}")


import os
import cv2
import csv
import random
import numpy as np

from Processing.qrcode import constants, main
from Processing.ImageModification import Modify_Image
from Processing.QRHelper import QR_Helper
from Processing.OQRGenerator import OQR_Generator

# Supported image formats
SUPPORTED_FORMATS = {
    'png': '.png',
    'jpg': '.jpg',
    'jpeg': '.jpeg',
    'bmp': '.bmp',
    'tiff': '.tiff',
    'tif': '.tif',
    'webp': '.webp'
}

def get_image_extension(format_str):
    """
    Get the proper file extension for the given format.
    Returns extension with dot (e.g., '.png', '.jpg')
    """
    format_lower = format_str.lower().strip('.')
    return SUPPORTED_FORMATS.get(format_lower, '.png')

def convert_image_format(image_data, target_format):
    """
    Ensure image can be saved in the target format.
    Handles color space conversion if needed for specific formats.
    
    Args:
        image_data: numpy array of image
        target_format: target format string (e.g., 'png', 'jpg', 'jpeg')
    
    Returns:
        Tuple of (processed_image, save_params)
    """
    target_format = target_format.lower().strip('.')
    
    # For JPEG/JPG, we need to ensure it's in BGR format and good quality
    if target_format in ('jpg', 'jpeg'):
        # JPEG doesn't support alpha channel, ensure BGR
        if len(image_data.shape) == 3 and image_data.shape[2] == 4:
            image_data = cv2.cvtColor(image_data, cv2.COLOR_BGRA2BGR)
        return image_data, [cv2.IMWRITE_JPEG_QUALITY, 95]
    
    # For PNG, we can save directly
    elif target_format == 'png':
        return image_data, [cv2.IMWRITE_PNG_COMPRESSION, 9]
    
    # For BMP, ensure proper format
    elif target_format == 'bmp':
        if len(image_data.shape) == 3 and image_data.shape[2] == 4:
            image_data = cv2.cvtColor(image_data, cv2.COLOR_BGRA2BGR)
        return image_data, []
    
    # For TIFF variants
    elif target_format in ('tiff', 'tif'):
        return image_data, [cv2.IMWRITE_TIFF_COMPRESSION, 1]
    
    # For WEBP
    elif target_format == 'webp':
        return image_data, [cv2.IMWRITE_WEBP_QUALITY, 95]
    
    # Default fallback to PNG
    else:
        return image_data, [cv2.IMWRITE_PNG_COMPRESSION, 9]
   

def folderGeneration(direcs):
    for direc in direcs:
        os.makedirs(direc, exist_ok=True)
            
def readValues(fileName):
    with open(fileName, "r") as f:
        data = f.readlines()
    return [x.rstrip('\n') for x in data]


# Far, Near, Very Near
def generateOQR(name, type, data3, data2, data1=None, format='png'):
    """
    Generate OQR code and save in specified format.
    
    Args:
        name: Name for the generated QR code
        type: Type of QR code ("2" or "3")
        data3: Third data field
        data2: Second data field
        data1: First data field (optional, None for Type 2)
        format: Output format - 'png', 'jpg', 'jpeg', 'bmp', 'tiff', 'webp' (default: 'png')
    
    Returns:
        Path to the generated QR code image, or None if generation failed
    """
    fn_error = "H"
    n_error = "H"
    f_error = "L"
    oqr_generator = OQR_Generator()
    
    if type == "2":
        result = oqr_generator.generateOQR(name, type, [n_error, f_error], [data2, data3])
    elif type == "3":
        result = oqr_generator.generateOQR(name, type, [fn_error, n_error, f_error], [data1, data2, data3])
    else:
        print("Invalid Type")
        return None
    
    if result is not None and len(result) > 0:
        color_img = np.array(result[0]).astype(np.uint8)
        color_img = cv2.cvtColor(color_img, cv2.COLOR_GRAY2BGR)
        
        # Ensure static/generated directory exists
        os.makedirs("static/generated", exist_ok=True)
        
        # Get the correct file extension for the format
        file_ext = get_image_extension(format)
        output_path = f"static/generated/{name}{file_ext}"
        
        # Convert image if needed and get save parameters
        processed_img, save_params = convert_image_format(color_img, format)
        
        # Save the main OQR image
        if save_params:
            cv2.imwrite(output_path, processed_img, save_params)
        else:
            cv2.imwrite(output_path, processed_img)
        print(f"✓ OQR saved: {output_path} ({format.upper()})")
        
        # Generate and save individual traditional QR images for each value as fallback
        try:
            qr_helper = QR_Helper()
            if type == "2":
                vals = [data2, data3]
            else:
                vals = [data1, data2, data3]
            
            for idx, val in enumerate(vals):
                if not val:
                    continue
                try:
                    qr = qr_helper.generateTraditionalQR(str(val), None, constants.ERROR_CORRECT_H)
                    mat = qr_helper.convertQRToBinary(qr)
                    qr_img = qr_helper.generateQRImage(mat).astype(np.uint8)
                    qr_path = f"static/generated/{name}_qr{idx+1}{file_ext}"
                    
                    # Convert sibling QR images too
                    processed_qr, qr_save_params = convert_image_format(qr_img, format)
                    if qr_save_params:
                        cv2.imwrite(qr_path, processed_qr, qr_save_params)
                    else:
                        cv2.imwrite(qr_path, processed_qr)
                    print(f"✓ Sibling QR saved: {qr_path} ({format.upper()})")
                except Exception as e:
                    print(f"✗ Failed to generate sibling QR {idx+1}: {e}")
        except Exception as e:
            print(f"✗ Failed to generate sibling QR files: {e}")
        
        return output_path
    else:
        print(f"✗ Failed to generate OQR: {name}")
        return None


def encode(name, type, data3, data2, data1=None, format='png'):
    """
    Encodes data into an OQR (Optimized QR) code in specified format.
    
    Args:
        name: Name for the generated QR code
        type: Type of QR code ("2" or "3")
        data3: Third data field
        data2: Second data field
        data1: First data field (optional, None for Type 2)
        format: Output format - 'png', 'jpg', 'jpeg', 'bmp', 'tiff', 'webp' (default: 'png')
    
    Returns:
        Path to the generated QR code image, or None if generation failed
    """
    # Validate format
    if format.lower().strip('.') not in SUPPORTED_FORMATS:
        print(f"✗ Unsupported format: {format}. Supported: {', '.join(SUPPORTED_FORMATS.keys())}")
        format = 'png'
    
    return generateOQR(name, type, data3, data2, data1, format)


if __name__ == "__main__":
    print("Testing Type 3 OQR...")
    encode("Test3", "3", "3", "2", "1")
    
    print("\nTesting Type 2 OQR...")
    encode("Test2", "2", "B", "A")