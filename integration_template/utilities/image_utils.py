import cv2


class ImageUtils:
    @staticmethod
    def get_image_comparison_by_hash(size, max_val, bit_range, *args):
        result = []
        for file_name in args:
            image = cv2.imread(file_name)
            resized = cv2.resize(image, size, interpolation=cv2.INTER_AREA)
            gray_image = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
            avg = gray_image.mean()
            ret, threshold_image = cv2.threshold(gray_image, avg, max_val, 0)
            _hash = ""
            for x in range(bit_range):
                for y in range(bit_range):
                    val = threshold_image[x, y]
                    if val == max_val:
                        _hash = _hash + "1"
                    else:
                        _hash = _hash + "0"
            result.append(_hash)
        return all(result[i] == result[i+1] for i in range(len(result)-1))
