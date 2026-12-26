# Angle finder

Click three points on a picture and it shows the angle between them. Built in April 2022 with Python and OpenCV.

https://user-images.githubusercontent.com/68626539/165131170-56fcf76d-d520-420e-974e-b9fa075fa6d2.mp4

## Run it

You need Python 3.

```
git clone https://github.com/Am1r8/Angle-Finder
cd Angle-Finder
pip install -r requirements.txt
python script.py
```

It opens a picture of a protractor, so you can check the result. To use your own picture, add its name: `python script.py photo.jpg`.

1. Click the corner of the angle.
2. Click a point on each of the two lines. The angle appears next to the corner, from 0 to 180 degrees.
3. Press `r` to start again, or `q` to quit.

## Tests

```
python test_script.py
```

The formula was corrected in December 2026, and the tests check it. The film shows the 2022 version. The window itself wasn't opened again in 2026.

Amir Soleimanian
