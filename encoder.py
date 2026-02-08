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
def generateOQR(name, type, data3, data2, data1=None):
    fn_error = "H"
    n_error = "H"
    f_error = "L"

    oqr_generator = OQR_Generator()

    if type == "2":
        result = oqr_generator.generateOQR(
            name,
            type,
            [n_error, f_error],
            [data2, data3],
        )

    elif type == "3":
        result = oqr_generator.generateOQR(
            name,
            type,
            [fn_error, n_error, f_error],
            [data1, data2, data3],
        )

    else:
        raise ValueError("Invalid OQR type")

    if result is not None:
        color_img = np.array(result[0]).astype(np.uint8)
        color_img = cv2.cvtColor(color_img, cv2.COLOR_GRAY2BGR)

        # Save to static/generated directory
        output_path = f"static/generated/{name}.png"
        os.makedirs("static/generated", exist_ok=True)
        cv2.imwrite(output_path, color_img)
        return output_path

    return None


# 🔑 Flask-facing wrapper
def encode(name, type, data3, data2, data1=None):
    return generateOQR(name, type, data3, data2, data1)


# Local testing only
if __name__ == "__main__":
    encode("Test3", "3", "3", "2", "1")
    encode("Test2", "2", "B", "A")