# import os
# import cv2
# import csv
# import random
# import numpy as np

# from Processing.qrcode import constants, main
# from Processing.ImageModification import Modify_Image
# from Processing.QRHelper import QR_Helper
# from Processing.ValueGenerator import ValueGenerator

# class OQR_Generator:
    
#     qr_helper = QR_Helper()
    
#     ecc_mapping =  {"L": constants.ERROR_CORRECT_L, "M": constants.ERROR_CORRECT_M, "Q": constants.ERROR_CORRECT_Q, "H": constants.ERROR_CORRECT_H}
#     patterns = [[10,10,10,10,10], [5,15,10,15,5], [10, 7, 16, 7, 10], [7,10,16,10,7]]
    
#     def __init__(self):
#         pass
    
#     def merge_nf(self, nqr, fqr, scale = 50):
#         # print(nqr)
#         nqr_np = 1-np.array(nqr, dtype=int)
#         fqr_np = 1-np.array(fqr, dtype=int)

#         mismatch_coords = np.argwhere(nqr_np != fqr_np)
#         scaled = np.repeat(np.repeat(fqr_np, scale, axis=0), scale, axis=1)

#         optical_pattern = np.zeros((5, 5), dtype=int)
#         optical_pattern[2, 1:4] = 1
#         optical_pattern[1:4, 2] = 1

#         #FarNear
#         basic_cdp_wb = np.repeat(np.repeat(optical_pattern, scale//5, axis=0), scale//5, axis=1)
#         basic_cdp_bw = 1- basic_cdp_wb

#         for i, j in mismatch_coords:
#             if nqr_np[i, j] == 1: #white in near
#                 scaled[i*scale:(i+1)*scale, j*scale:(j+1)*scale] = basic_cdp_wb
#             else:
#                 scaled[i*scale:(i+1)*scale, j*scale:(j+1)*scale] = basic_cdp_bw
        
#         return scaled
    
#     def merge_nnf(self, nnqr, nqr, fqr, scale = 150):

#         nnqr_np = 1-np.array(nnqr, dtype=int)
#         nqr_np = 1-np.array(nqr, dtype=int)
#         fqr_np = 1-np.array(fqr, dtype=int)

#         mismatch_coords_1 = np.argwhere(nnqr_np != nqr_np)
#         mismatch_coords_2 = np.argwhere(nqr_np != fqr_np)
#         scaled = np.repeat(np.repeat(fqr_np, scale, axis=0), scale, axis=1)

        
#         optical_pattern = np.zeros((5, 5), dtype=int)
#         optical_pattern[2, 1:4] = 1
#         optical_pattern[1:4, 2] = 1

#         #NearFar
#         basic_cdp_wb = np.repeat(np.repeat(optical_pattern, scale//5, axis=0), scale//5, axis=1)
#         basic_cdp_bw = 1- basic_cdp_wb

#         for i, j in mismatch_coords_2:
#             if nqr_np[i, j] == 1: #white in near
#                 scaled[i*scale:(i+1)*scale, j*scale:(j+1)*scale] = basic_cdp_wb
#             else:
#                 scaled[i*scale:(i+1)*scale, j*scale:(j+1)*scale] = basic_cdp_bw
        

#         for i, j in mismatch_coords_1:
#             if nqr_np[i, j] == 1: #white in near
#                 if fqr_np[i, j] == 1: #white in far:
#                     scaled[i*scale+70:i*scale+80, j*scale+50:j*scale+100] = np.zeros((10, 50), dtype=int)
#                 else:
#                     scaled[i*scale+70:i*scale+80, j*scale+60:j*scale+90] = np.zeros((10, 30), dtype=int)
#                 scaled[i*scale+50:i*scale+100, j*scale+70:j*scale+80] = np.zeros((50, 10), dtype=int)
#             else:
#                 if fqr_np[i, j] == 1: #white in far:
#                     scaled[i*scale+70:i*scale+80, j*scale+60:j*scale+90] = 1-np.zeros((10, 30), dtype=int)
#                 else:
#                     scaled[i*scale+70:i*scale+80, j*scale+50:j*scale+100] = 1-np.zeros((10, 50), dtype=int)
#                 scaled[i*scale+50:i*scale+100, j*scale+70:j*scale+80] = 1-np.zeros((50, 10), dtype=int)
#         return scaled
    
#     def add_noise(self, img):
#         mean = 0
#         stddev = 20
#         noise_1 = np.random.normal(mean, stddev, img.shape).astype(np.float32)
#         noisy_img_1 = img.astype(np.float32) + noise_1
#         noisy_img_1 = np.clip(noisy_img_1, 0, 255)  # Keep values valid

#         return noisy_img_1.astype(np.uint8)

#     def generateOQR(self, name, type, error, values, defaultMask=-1):     
#         print("Generating OQR for ", name)
#         qrs = []
#         qrs_binary =[]
#         qrs_image = []
#         generated_version = None
        
#         max_len = max(len(s) for s in values)
#         values = [s.ljust(max_len) for s in values]
        
#         for i, val in enumerate(values):
#             qrs.append(self.qr_helper.generateTraditionalQR(val, None, self.ecc_mapping[error[i]]))
#             qrs_binary.append(self.qr_helper.convertQRToBinary(qrs[-1]))
            
#             if generated_version is None:
#                 generated_version = self.qr_helper.determineQRVersion(qrs[-1])
#             else:
#                 if not generated_version == self.qr_helper.determineQRVersion(qrs[-1]):
#                     print("Version Mismatch")
#                     return "Version Mismatch"

#         if type == "2":
#             oqr_images = self.merge_nf(qrs_binary[0], qrs_binary[1], 50)
            
#         if type == "3":
#             oqr_images = self.merge_nnf(qrs_binary[0], qrs_binary[1], qrs_binary[2], 150)

#         qrs_image.append(oqr_images*255)

#         return qrs_image



import os
import cv2
import csv
import random
import numpy as np

from Processing.qrcode import constants, main
from Processing.ImageModification import Modify_Image
from Processing.QRHelper import QR_Helper
from Processing.ValueGenerator import ValueGenerator

class OQR_Generator:
    
    qr_helper = QR_Helper()
    
    ecc_mapping =  {"L": constants.ERROR_CORRECT_L, "M": constants.ERROR_CORRECT_M, "Q": constants.ERROR_CORRECT_Q, "H": constants.ERROR_CORRECT_H}
    patterns = [[10,10,10,10,10], [5,15,10,15,5], [10, 7, 16, 7, 10], [7,10,16,10,7]]
    
    def __init__(self):
        pass
    
    def merge_nf(self, nqr, fqr, scale = 50):
        # print(nqr)
        nqr_np = 1-np.array(nqr, dtype=int)
        fqr_np = 1-np.array(fqr, dtype=int)

        mismatch_coords = np.argwhere(nqr_np != fqr_np)
        scaled = np.repeat(np.repeat(fqr_np, scale, axis=0), scale, axis=1)

        optical_pattern = np.zeros((5, 5), dtype=int)
        optical_pattern[2, 1:4] = 1
        optical_pattern[1:4, 2] = 1

        #FarNear
        basic_cdp_wb = np.repeat(np.repeat(optical_pattern, scale//5, axis=0), scale//5, axis=1)
        basic_cdp_bw = 1- basic_cdp_wb

        for i, j in mismatch_coords:
            if nqr_np[i, j] == 1: #white in near
                scaled[i*scale:(i+1)*scale, j*scale:(j+1)*scale] = basic_cdp_wb
            else:
                scaled[i*scale:(i+1)*scale, j*scale:(j+1)*scale] = basic_cdp_bw
        
        return scaled
    
    def merge_nnf(self, nnqr, nqr, fqr, scale = 150):

        nnqr_np = 1-np.array(nnqr, dtype=int)
        nqr_np = 1-np.array(nqr, dtype=int)
        fqr_np = 1-np.array(fqr, dtype=int)

        mismatch_coords_1 = np.argwhere(nnqr_np != nqr_np)
        mismatch_coords_2 = np.argwhere(nqr_np != fqr_np)
        scaled = np.repeat(np.repeat(fqr_np, scale, axis=0), scale, axis=1)

        
        optical_pattern = np.zeros((5, 5), dtype=int)
        optical_pattern[2, 1:4] = 1
        optical_pattern[1:4, 2] = 1

        #NearFar
        basic_cdp_wb = np.repeat(np.repeat(optical_pattern, scale//5, axis=0), scale//5, axis=1)
        basic_cdp_bw = 1- basic_cdp_wb

        for i, j in mismatch_coords_2:
            if nqr_np[i, j] == 1: #white in near
                scaled[i*scale:(i+1)*scale, j*scale:(j+1)*scale] = basic_cdp_wb
            else:
                scaled[i*scale:(i+1)*scale, j*scale:(j+1)*scale] = basic_cdp_bw
        

        for i, j in mismatch_coords_1:
            if nqr_np[i, j] == 1: #white in near
                if fqr_np[i, j] == 1: #white in far:
                    scaled[i*scale+70:i*scale+80, j*scale+50:j*scale+100] = np.zeros((10, 50), dtype=int)
                else:
                    scaled[i*scale+70:i*scale+80, j*scale+60:j*scale+90] = np.zeros((10, 30), dtype=int)
                scaled[i*scale+50:i*scale+100, j*scale+70:j*scale+80] = np.zeros((50, 10), dtype=int)
            else:
                if fqr_np[i, j] == 1: #white in far:
                    scaled[i*scale+70:i*scale+80, j*scale+60:j*scale+90] = 1-np.zeros((10, 30), dtype=int)
                else:
                    scaled[i*scale+70:i*scale+80, j*scale+50:j*scale+100] = 1-np.zeros((10, 50), dtype=int)
                scaled[i*scale+50:i*scale+100, j*scale+70:j*scale+80] = 1-np.zeros((50, 10), dtype=int)
        return scaled
    
    def add_noise(self, img):
        mean = 0
        stddev = 20
        noise_1 = np.random.normal(mean, stddev, img.shape).astype(np.float32)
        noisy_img_1 = img.astype(np.float32) + noise_1
        noisy_img_1 = np.clip(noisy_img_1, 0, 255)  # Keep values valid

        return noisy_img_1.astype(np.uint8)

    def generateOQR(self, name, type, error, values, defaultMask=-1):     
        qrs = []
        qrs_binary =[]
        qrs_image = []
        generated_version = None
        
        max_len = max(len(s) for s in values)
        values = [s.ljust(max_len) for s in values]
        final_values = []
        for i, val in enumerate(values):
            qrs.append(self.qr_helper.generateTraditionalQR(val, None, self.ecc_mapping[error[i]]))
            qrs_binary.append(self.qr_helper.convertQRToBinary(qrs[-1]))
            
            if generated_version is None:
                generated_version = self.qr_helper.determineQRVersion(qrs[-1])
            else:
                while (not generated_version == self.qr_helper.determineQRVersion(qrs[-1])):
                    qrs_binary.pop()
                    val+= " "
                    qrs.append(self.qr_helper.generateTraditionalQR(val, None, self.ecc_mapping[error[i]]))
                    qrs_binary.append(self.qr_helper.convertQRToBinary(qrs[-1]))
                    
            final_values.append(val)

        oqr_images = None
        if type == "2":
            oqr_images = self.merge_nf(qrs_binary[0], qrs_binary[1], 50)
            
        if type == "3":
            oqr_images = self.merge_nnf(qrs_binary[0], qrs_binary[1], qrs_binary[2], 150)

        if oqr_images is not None:
            qrs_image.append(oqr_images*255)

        return qrs_image

        return qrs_image