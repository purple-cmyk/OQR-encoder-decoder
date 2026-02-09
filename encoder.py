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
#     fn_error = "H"
#     n_error = "H"
#     f_error = "L"

#     oqr_generator = OQR_Generator()

#     if type == "2":
#         result = oqr_generator.generateOQR(
#             name,
#             type,
#             [n_error, f_error],
#             [data2, data3],
#         )

#     elif type == "3":
#         result = oqr_generator.generateOQR(
#             name,
#             type,
#             [fn_error, n_error, f_error],
#             [data1, data2, data3],
#         )

#     else:
#         raise ValueError("Invalid OQR type")

#     if result is not None:
#         color_img = np.array(result[0]).astype(np.uint8)
#         color_img = cv2.cvtColor(color_img, cv2.COLOR_GRAY2BGR)

#         output_path = f"{name}.png"
#         cv2.imwrite(output_path, color_img)
#         return output_path

#     return None


# # 🔑 Flask-facing wrapper
# def encode(name, type, data3, data2, data1=None):
#     return generateOQR(name, type, data3, data2, data1)


# # Local testing only
# if __name__ == "__main__":
#     encode("Test3", "3", "3", "2", "1")
#     encode("Test2", "2", "B", "A")
import os
import cv2
import numpy as np

from Processing.qrcode import constants, main
from Processing.ImageModification import Modify_Image
from Processing.QRHelper import QR_Helper
from Processing.OQRGenerator import OQR_Generator


def folderGeneration(direcs):
    for direc in direcs:
        os.makedirs(direc, exist_ok=True)


def readValues(fileName):
    with open(fileName, "r") as f:
        data = f.readlines()
    return [x.rstrip("\n") for x in data]


# Far, Near, Very Near
def generateOQR(name, qr_type, data3, data2, data1=None):
    fn_error = "H"
    n_error = "H"
    f_error = "L"

    oqr_generator = OQR_Generator()

    if qr_type == "2":
        result = oqr_generator.generateOQR(
            name,
            qr_type,
            [n_error, f_error],
            [data2, data3],
        )

    elif qr_type == "3":
        if not data1:
            raise ValueError("Very Near data required for Type 3")

        result = oqr_generator.generateOQR(
            name,
            qr_type,
            [fn_error, n_error, f_error],
            [data1, data2, data3],
        )

    else:
        raise ValueError("Invalid OQR type")

    if result is None:
        return None

    result_array = np.array(result[0])
    
    if result_array.dtype == object or result_array.dtype.kind in ('U', 'S', 'O'):
        color_img = np.vectorize(lambda x: int(str(x).replace('V', '0').replace('X', '255')))(result_array).astype(np.uint8)
    else:
        color_img = result_array.astype(np.uint8)

    color_img = cv2.cvtColor(color_img, cv2.COLOR_GRAY2BGR)

    os.makedirs("static/generated", exist_ok=True)
    output_path = f"static/generated/{name}.png"
    cv2.imwrite(output_path, color_img)

    # Also generate and save individual traditional QR images for each value
    try:
        qr_helper = QR_Helper()
        os.makedirs("static/generated", exist_ok=True)
        if qr_type == "2":
            vals = [data2, data3]
        else:
            vals = [data1, data2, data3]

        for idx, val in enumerate(vals):
            if not val:
                continue
            try:
                qr = qr_helper.generateTraditionalQR(val, None, constants.ERROR_CORRECT_H)
                mat = qr_helper.convertQRToBinary(qr)
                qr_img = qr_helper.generateQRImage(mat).astype(np.uint8)
                qr_path = f"static/generated/{name}_qr{idx+1}.png"
                cv2.imwrite(qr_path, qr_img)
            except Exception:
                pass
    except Exception:
        pass

    return output_path


# 🔑 Flask-facing wrapper
def encode(name, qr_type, data3, data2, data1=None):
    """
    Encodes data into an OQR (Optimized QR) code.
    
    Args:
        name: Name for the generated QR code
        qr_type: Type of QR code ("2" or "3")
        data3: Third data field
        data2: Second data field
        data1: First data field (optional, None for Type 2)
    
    Returns:
        Path to the generated QR code image, or None if generation failed
    """
    return generateOQR(name, qr_type, data3, data2, data1)


# Local testing only
if __name__ == "__main__":
    encode("Test3", "3", "3", "2", "1")
    encode("Test2", "2", "B", "A")