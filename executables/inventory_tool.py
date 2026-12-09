import pandas as PD
import PySimpleGUI as SG
import requests
from datetime import datetime
from pdfme import build_pdf
import configparser
import barcode
from barcode.writer import ImageWriter
import os
import errno

my_icon64 = b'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'
my_icon64 = b'iVBORw0KGgoAAAANSUhEUgAAAEcAAABYCAYAAACnMOpRAAAioElEQVR4nO2cd3Bd153fP+fe19EJgCABkmAnxSKqmZKsYsm2TIuKVWzJWpd1srOz9mQm8SR/ZSZtd5NM/vc42dnJrJKsHVeJtopXsiRLa8mySFpiJwECRAcJggDRy6v3nszv3HMfLkCQEiW5TOLDeXx47957yvf8+u93Hvyx/bH9sX3ETf0exlOR13vNQUfeo68/tv8fKMexLxnLB7yl5LPcJPTy5OLavrTtS17/z7BVOGYCiNvFhgsOcQqxMEDaVxEo/K5ZKvZb6ldFFl1Q9g/54gZoPQc75mEDsApoAKqAtL1FwMgCM8BlYDgDvVugrR36hOwENR3AlIiAqP/QKUfZdzNRy0dKBQCsBFqBHcCNCdhSAc1xaIpB0o2Qjay0BPkiXJqDoQKcA04CbUA/MKLhslPG6MqxP8rFfNTyxZeX/LEOWi/B57LwSWA7UJ2G9A2Q2QjJZlC1QMaScQmYByaBIdA9kG+H+awii2Iazdm04vWmal4YmKLf11eO+4cGjooIXDPLJDRn4UbgTuCT9bC3FRLrAsDYCKwFmsGrAT8DOga6BGoe1BQ4Q+AOKujRMEDw6ofCGPwGeB04mE5zMp9jyIIUDv8HpfIdKy9Ma4E1MfgG8JbIjpVQeAL874DuBD0Feg70POhiAIj2QPv2vWS/l+tzCj2l0J0K/Z0E+ola/JW1FIgZmfRWzOEbLStYE5lLKOt+75Sj7GSEG/iXkHwKds3DZ4F9TXD3LaDuAm4Dby94dcEzoXaKzmFhLipi/AV/aVbiT2xD/6YB990c7q8H4Gg/+tKs2YCXM3F+/uetnP52F3n7bOzDCuqPEhxVDbdOw5cVfL4WWvcDX4bifRAXmYKdrfNeg4eSWVmJWw3+zeAKgzbB/Az8sofi948Tf7EDJrP0a/hJdYzvT5c4Yp/+0OB8GFXu2oFLn4XkUbh5BJ4AHtkNrQ8K6QC3g84EsqhM6t7VjL+opSNNg24GfROoG6zSj0OmBv++zeh0HNbUwEudtJ68yCPTJfTKKmK33MWxn//cUFAoqL3fNThKBv1LcP4rbC3C4y48sgo2PgL+n0FpQ9B/omTXG1p8V21RMSomYiOwB/gYUAt+DrwsqBhOJkni/i3462spJWLExubZODzDIyMz6Nd+ztxfwpm/DjblA6/xgwguN9z0J8D9KbQWAxnz2HbYIFL4SYyFV74vavL61xLnISnJctYD9wC3Biai74FoJNNX2FkMtaEB98kb4Rt3wPaVxrB8TObz0yZaZX5L2P+62gdFVSsovQwr8vCAAw/VwcYHQH8ZSpsCMGIlO6P40ocjM14wAGzLWF2/O3hpsZ2z4JTASSzYxAKWV0DFFO7O1ZRSGn98Gnd4ho0TczzUcYmpPnhGKcajluJvCxwVIQLlBqp2twdfaoK9InwfBb3e7lDI5JYYotNTocxxVNBRWWxWANuAmwLS0+mAlUTHxwLKCvqR5+wneVQAWr8CHr0VPZ1BvXicvZfG0F6MDlfzRslbJMmif3+k4BDucx3sGYVHXbhtJ6S/CN6t4LsQjzC6AXMUHLF6xdBrBD8mfck/ba0+ubMeEJLbBWwGXQEqD650lkJTRI9Oo+YLqEwc3ViFH3dQFFDiorhNcOteSrmb0f0l0qNvcVupxKONjUyOjnJiQf/99sDR1kavHofPu/D4Rqi8PzCD3Uorw0IUxXvsAk6BP2rl602WONxQTUun9aDkws7AFdXJ4GG5rhzwctAxCscvokdn0Y0VcGMLbK6GlAuqLnBMKu8gduc86v4RGLhAZU8vj49fZhrodRymff/6zJf3C44K378AFU/DLg/uroM1nwMehmJ1IFqUrFes2x5Qr4I6Buo8MGe5plXBTRr2adgsFLES5W8BtStQ2yoBugBOoPx112XUy52o40Oo/kmYK0BFHNb2wM0t8MDtsHErOrYNpRKo6gQ8/DDF8RHi/+t/s2ZigrvFSPzCFzj59NPGbStv9EcBjoraCm8EbtGDCjZsB/0oqN0WlBDBbuBZ4O8CkASXkRgUSlCJYkWrJpPT8GQNrLkZHPHTxcFS4OYt+Tlwfgqea4Nv/xr6J83CxmMucyXPiOXGjReomGlFPZaGbWIDWU22ewfq0cfg4CH0oUNs0JoH33iDWevZSxMJZiIfHxYcaULdpqdZuDUGj22B1feDt22xEvZnwHkR9PcCYCTU8CbwdimIz2TQPNAPn/4uNDk18GcbULXNaJEdxRy4MlAaPTmJevoU+rtHDTDDwGvAKyXPgCQ67OM9w3zi+79gc3ItNO9BVVfgoxFJpLZtQ99/P97kJKs7O3l0aopupTgp8RPff3+s9b5ljgdOFdTPwm1p2CmW/D4oZCAm1+xWiGPJL8A5AxMuvLYTfnAmcEBNW+kwPOLhnoB9zynqPwHc4uNRJFY22Ry8nnFiz7XhnLjIuKv45coqvjsyyythPzs303Wmk9LpMzS++ip1994Lt9yKdkRG+TiZDGrfPvzhYVJ9fezKZrmtspJ/mJlhTAD6KIxAV/57AnQTNBbgXpmXyD/rTCrRQNa60r3gCAp9weduD/7hb+FIaLPJ+7/bxkEPvieyemAaTgzD2BS+sEM8gZb3sQn8E0MwMGn70fyff7WLg3LNGIIa/va/cMSDn8n1vn5469fQ2xuEK4T6Mhn0rbeh7vg4VNWYfgSge5uajF4I2cn9MOA40tEz4E1ASxH2V8CGHVDaEfhMslHlNghKvL5pmE7A6RScvgeyPsQ11PqQ+Ndnma2CwwnozE+TbxuEwRGULNpNGZJn8DKq7RLkS+QTLh1VVRz+94eY8TUJran1NfF7vkQ2leJ0Isbp6SmmjxyBwcEFdpGJVWRwbr0RfftNlGqq2eD77B+ZoMVxypaV82HAURFpvFnBvdug+dOgJFAVCT0Ye2Y8CEb5E9BdgPYciNwlEiAvCgXNQK4IA/MlRgan0YPTxEywKoEv74NTxAan0PNFRooe/TMz5Pwl/Qj15HLkCiXaJybp7u/HH5cJ2Ln4OlAkq1bD3fehNmymWQvlF9ksi7KspT4IOMq++4+D+zFY4cMWH9bugtg+0LVBQMpYu2Ez4U2FzsGIBMblu/+wMIbZrdIPDSnHJAbsw+WpHN5kLqAcYsYYZjKPmsri+T6X5T7xQOxzYYgZzyv3O5zPMTI1hZ6ZiyxMQbGIGgR9YTU6Wyu9s9aBLU1bqH/88bLGuipIVxPIThjnfh2qioH7tzMFCdG6EkGQm/IRbztcfSlwDiV+XPKh9J+W+JqxJ8vplpKvKZQ0vrdEocpn+V6u21hRyT5Xbq5r+i05DiXfxy+VDGDlls9D1yT8bBgOzKCGHePNJ1SJnUO93PL0KIdshiO63itAuBo4CAJjUJ2DOzKwZ5t1eZZ626ElZOITAeJJm2qJCeVF83elYMfENEi5DhUJFycWaKgAhjzERDjFcFyXCschFX0ufP3QUqAZxyHpxKHWRtQEtTfOw9+dgOc64EIO5dWhRRT7CW6kyO2MUR2hF+e62coJ/m4owK31sOEuUOsjEyzHOoW/fZQYH42g0tDgm9g58QOLo3E6dsB8FpdppatoqM8Qq09iHCQ8lKi/+haobybmxmnwfZPSce1z5X7+5E/M57jv01JZQcPqlajqKjOYOjaF+kEb/P1pOHU+mJu7CqVbUTrNBnzDCQ2LArPXAY4fCuIgQcD2Zkh/HNhizAgLjrIGjv3cpPA3VKJqkqxLuOyqSZIQHyrKwvJMfZqMq2hNxlmxYSVsqqQkljFCLdtg02cobbwNkhWscF1a6+vJ2HEW+nEgWUMCxc6WRtbdfAOqkMb/SSfqb46iXu6GCWEaMfh8lF6BZ0Ih1SYoInHF5ggkVw0zXUExWAD+rZj7QdhJNlNLnqXOAid3uhqckFNT0LIFfdtWVEM1tQWPnVN5bvqLBiotqc3K+4O3UzWW5U5Ps7U2QUKMprWN+E6d8a2UsxvW3oO/8w6oXUHC89g6NsadDz5IldUy4gZw12NU5qe4SWl2raindsVm1BkP/Z3TcOA0XJwGNwGJhF19JT6rjZuibQxgPXeb9ZmI5nIUtCw44jArSHw78JN3JCC1DtTGMB6jwriDjVVJpO42aPoM3HMHbGgy90l282vP5/ncNz9BbTIG8v7mUT4P/IUbZ8uWFbCrDtJrcNXNkN8R2AjpKtxdN8CWzUbwbgG+/uabfP6b36Q2mYS7v0zdr14Wf5evpWCdXwud1fDKNLzZB1NTgZaQeZY8SxdplIlB16JwlMixHRw16xPqWxR/W0SiS8AKSSwxA7tisLMZ3LXWq5auTRxGLA7ZSdHpIqn3QHwrzqYcfGoY3XOZyo7L3H9+mti33hC3ku5vvWGc1scyLvd/bBWJh7bjr9mKw3YCCOQu2WmN27IK9j+Inpqk4p13uG9yEr71LSPke976von87E8muSfZTOXlFvThPGpoFGd6LmB1oRpRlzZMEawtroIxqrXLFDuZM9EjSTHnl1n/FeAY5Gx+O1WEbXWwbQ+kNi1oJVVmJfEj7rCZgRXGRJOIA1/Ygapw4X8cpubgABLuucVOIIlL3S1rSHz9Fth/L07V3eBvBkdiHpaOxeYRk//JL6KqhCp9Er/6lYko7wr7SSlqqzaQkWTYyEZUfgYKIl9iAd+bDGGUHopCHwrqlMSMUmT9beTNtqbwmbXUc03KMS0eaIWU8GUlNOxSqE0ihzSuIxpFBhcxLUS5SySx9Tot/qtqYf92dNFHbW2kYnSOiqIHCQeaK+COTfgP3Ae1d+AIxQhbSjMy1/pOInBr6+CBB/BzOdi6jfToJdKi5sXsHtRwqQHym9FzFShyVg4KOLaPxRFvpYxKXIXHelwu0UBelK9OGfNwmbYUnHKum0BotVRDwto3JSe091aButOCI7I/ZLFQgpVgZSXqn94GD98AQzMwX4CqJDRVQt16nMTtgeoTi2iR9ycLjHzR0Ijzla/C/odgdATm56BtCn50AfomYL6EMvaRRAStJrmiRUNb6VSJlOvi5oXxWoJ1GkO6vP5rgvOfoerfiDRX1MimbtFW3sTAk5yLqC1hJSmPEBYrLM7SyQRlBxNV6KZK/KYafApoY3ZtMtTi0IIqWWBMpCxcRLjZGgpFSCbMS69qwpfXK4Pow/OogSROPo2jZ1EmiGw3ZhHFSERbOpewYkLDjFT6fAnOrYDsC6DOiu5az+bPddPx/MzVwInWtqi/N0lXtirI1GuMBiSBI2UR/u3gCsXErTMV5hQjTUIGhueFkz1c5eIaUdoIWoTXpkCoSSBoUagsutmiLm1OR4JTswXcQxdx/+YoPCeB6WIgdENJEamyWGgCiiPODDCVhoF74Og/d2ivD0JxTkcGrbfSceZ0EMdbJHf0InBszNvpidFCiU11moyUL1SINbAFZbKPm6w0CvMryzWbbjEaTTqsts9tB39VObWyKCcebeK6y1cxC/rwLLzYC890wDvnLaWGLBR9tlz9FA+MMFeSXRJDWQXtn4GTX4ULN6lAOIrlVpeB8U1wQdirN/Cj9RXgLOo757M6Bq3NDhXrKsHdbDKPiq3GeQsoJgRhuQ4k3SKsJTtfBbrVsmE0qRUxwcMW4hRqLVn80Cy81g/iDrzeEzybSNtiQcsEZaIRNSVsFBOyMu4qjDfDuU/BsS9Dz6eDWcZmwBMyFvUw3Qq51cvF3RdTTnBNzO3VcYeNa+pIr9sKCVHEa3FkMar0Hu6qb3fWsSJdMgvb7N/R+5ZpYpcQAadjAp49BwfOQsfIQu2E9fyvbF4s6FuMEOlrZBuceRROPQ6jWxZG99J2x9akoVt0zeol9LwInKWtIe6ysqUJd81WvNg6XKOVpiPFHdEWdiegyKREFoi7KBS3NSgbMS0Ud0spxi42BCVbhM5JeP4c/LQDjg0Fz8ZTVisvDS4YTlCQtBSTz8DFrdD+cADO0E2W0iVp5BrXHNZ60CI5yJWQtbmLxS0WpWhLORJuaIzHqW5pMn6P7Icr2QGjLq+mKkMPRXpcY9lI7GGRNwt7tmyT+I0I1IRl03eG4Ydn4aVuuDAZ8pqVRcvJOdFKcpPkWkXO9e2F409C52dhqmVhiSKLghuj4IjNLHFliQ2YIqyQt2JRRrMDi61b6zqo1XXGoNMi9EWGibos2zJRUEKKEY201pZFbogAcxWKEUDkFQreiRwcuQTPCDA9MDBmdzARjCuG5GLjTtSiRIas4J2tg97b4OQTFpgwmGuFoBeqN7l5lQ4qfSVOYIySFaDmovUAIThm+oUSrlJmeVVxF5oqjKZSkqcuFRduXphcpDwxYf130WhrrUaL3rNcs2Z+2N4chKdOwlvnTbWWeU4KDUTGXLX8SFhKJpVX0PEJeOfPoe8uyMl6rRElXnK5GfIWy834EcHETR5sLRSGLG+YWUfXqx/YZFx4EU6VlXH0CvFkxWctLbEjQooREs5bCtlsKUaASUaAWaKqw/oaYSWRMeIkSrHxy1IvcjYAaEosDnEebenjYqvXxgyElUTwSthsQlT1Pjj5Bei9F/KWZI11KAItqlal5MKApbRhkiqZkl33A/IuPr25vki0nh4y5CXis2JFBlUhoNoo/WLLMwKQdBeo+mAjlhZ7LCMjTOmJrFFy6AV4pRf+29GApcSLVvHguoktLyfjTCJdEJYoUQW07YOD/wIu3BKwmTG5tWW7Kx+X+oTgL7H762SoCm3Wfbo2Ak4gc0IFNpYzNLAqE6diZSVIDMZE0qLFGyHFCHUK8GItb7OQXiPRYdZpHUKRMXJr/zT8oD3QSMcFGKFCEfrLsqFakDHxYpAJG2mF41+C05+Hi3tsDcjVmyxEKl8s3iqOSxKJgqmKLHqVZqw6wkiLxUgxgLKhOkVGyjyM9tCLYxllVS7hCjEdbrQghdeXoZZyetFeE3vm/Aw8dw7+5wk4J/UpMYglFwBcXI1lO3QlQuwFxt3lNXD60UDGjG1eELwhgMvslECjSZi8cxNFqhgySniKZCZLrgGKUhVUHjQAx8o0CaMoRWOtBScZZHYkvBXI9HDCK6zgDQNUYVtm40wdoFXBYTy5YwyeOgXPdUJfqKr1Mhav+eAEiR4nIpVHtgegtD0MExsigy2f3XXsrgX1A1L1InUpHaqGk7TjMUNVBvJiMldFnMzFMidkwqoU6bq0dfykR2Gjor3aaEHZFlHVYfHfks0SKjAOpgVtvginRgPj7pl2k/Y1yiKVhIItiFy81RaU0Eeaz8DwjQEoYvVO2cL1mJSZSmHP4t0ROgkM/uD7BEUaGeYm+thFh1KMMoxLjHTa8oIJPlwpcyw4csKlKkGqvgKdiBuv2sgclbR6TNhoc0Qjhb0s00SgmkJRBXkvMO6eOgE/64LJ+YU+8sINy3UglCDaSFgpl4TBvQHFdDwE2drIQMmIv7gYHIOx0U8l1jLErRxnN/1Uk1djVJCkSmdIiOHRsAScKyhHnITayjSqNoUfk9BiwVoBJohhjbvUtSlGZIoAEroDl+bh4BA82wkvd8GEsFIcUvGrUIyxyb1AVUvfEyuh9y5oexTO7YNs3TUpRtgoSjGVzNHKBXbRyXa6qWOWEkk8UiTI6GQw0/DwTrmVBbJdX1opaioTUJu0BYkV1rjbZt+jDsdVKKacBbVW7y/64HttwbsUKDlSJaogFxrry+x5GfDJFdD5ABz7CnR/KgDD2GmScA53abk5BB1kyLKFPm7mDJvpJ0GOOZOKUCQp6AwpP0HSUagabepXFyaxdHkyWkWFB7VxdHwVmq0oI2PEhpEzP6YaYCHkYBSQXYj4Pk7Uqx4Lwg3PdsHhQSgKK7lB2axYvYsoRocU40OF9aovboeOT0PbIwFLGfPfaiVj9S6mGBfPFHaFFNPIZTbRxw7OsZELZJinaO6SAIPGxdUpUjoeVEoLGaSCItdgYgvgBII8JdyQTkFVMzomVQM3oISlwuS4AeMqFBPaLyJrLs4GoDzdDkcvBYA6qQBIYaXliMUkycXAK7lwuTlQ1eIniXFn7gmNPwvSkiagCMUIPDXMsosudnOWZi4Rp0SWtC0eMxNQDo5OktSJwIUQhFJXRGBkwl/9U3NB2Ir0BqjaC84u8BuCTSwVTUnHEvsDpLohlw/ivSEnvDsM//0ofL8NTo0s5LgMvpFDH+XTmRK6F7mRkWps8apvgYNfh2NfhOFdy6C4uEnBRUA1wbXVnOd23uUm2mnhMilKRul6eEiFnVCGNs+IEZjEUo609D3cEwJkaNNYF0ePGp86Kf2n10OFhEAaFhC08VwdAmLK1OIgFRKxWDCr+RL0TMKP2+HpDhicXPCqQ+Nv0RqN72RpUlh1rhIubYZj/wxOP6mYql9go/J0r2xhqU6CEo1MspdedtKlqxkzYMxJEp642X2NVgKNABXInUXgJHvpFRxy4WgG8FzOSGoDTqoWMrYGQYBIxBakQi6Hf/48WupfGhth5cpyiN19axC+cxL+cRCGxPn3bVp2qWwJ32MSRXd9lCc1oj7n9mhOf0XR86TD1ArrdkracqEUK9oCJtJlcFoZ4A7Oso1LXooZf5Zpf4YcDgmqqVEZKh0f3y1SVL6hJVHxMSXgGEsYkrPMCg4TYQzZ7GcuZ4ANmE/i024wAXEhcjn0+fOori5iPT0wNAT5AjTUw/pWaNkA8xXoAxfguQHU7Iyt14lHKCZ0LRYK5bTJM45phxntICVr50rQPQ6FXwcRM0dc/AbhgHI2O5qYDCxeUahF1jLCHtp0M8cY44J7kSl3ginmySI+VDWV1LGCBhqooUaEsBJZI9Mw8V+73NKCCgwop1RCrZIUKSRkgwScsM3Nodva8X/8Y9yXXoKRkYCawshdRRpqN0F8D/7FFtSsqH97zNcww3K+oAAl8Zoe7XPUd5CMgtxcOAnFXhs1uwX8r/lwnwpMkBCU8GxIsCx5cKuhmKNUcVr30q7PcMId4KJhnbAJZVRQwXa2s5vdfhNNjnwWqomC4+GlfCOGVZB9+OUvcT3P2KtxI5AD7LTn4b99kNizz+K+8gp+V5cpuu6w9X4ycvWoUPN5bmCAenMMaDt+rAHlJ2yd39KAvPDCNIqzKM6g6NLTFEy/PZCdgmwNDhvRl7ag/ergEPU/kRIJcUfNkXtt8reKGubZQj+7OaMrOaL7OeEcoZte+sZ8iu32DLpEvoUPVs0xt83D21Kk6O5gB1VUeaKtIjInrtHJv+KvwtwF/OQnZXBikqPOBEa06upC/+hHcOCAKesQUJ5Op3kxm5WzHsZ2Xo3D3fg8QR+fpUDaUMxuU2IWsHEY8ArLE0W29OBy2NTmzqE5RIznKElttzkdvQ4//WnIPgIv3AUjFYGJ/oCvqRJ/wnSYZo4b6OdujhLnpD5FG0c5zUUuZDX6TQfnaR9fyqIvCkXEiO0uUdo/xtgTxzl+Q5EiddTptaw17CXU4+HFfPzkYQ4vgDM9bYJZ5rclRNaIGzY9jfvss/Dqq+QmJw0YL9TV8ez4OKfj8bJYHdzzWV5te4W5QoFJf5hP4tIqpaZUIycUHLRSeBLn1ZqCr+hF8y5wgQk0B4Hvso636RNgJGbjdqLvErt6HPyS4uid8JTkFzXIyVE5ljSittPJzfTpBgb8Dnrck5xiiEv9oOW8+bM3c/Pbxzgmrq20UpHibyqpnJ9jrpQl+7lznNtdT32iFikzFW1myNucncuSNULNgNPRgSqK6QiOyJuxMTh+HOfFF2FggKFYjJ9u2sRPOjqMK2tzAeb+wpGfcZkn+DkvMIYI9fOsoRPXVFBJ4D8pprBExtFMGXaK0WGo7ggpfkyO5+kJE8tivpey8NoArL4M2SRMJuCle2FjwmE3DdTr3XSpvbRTzyB9jOpjnGeQC+KlvZ0i9dRGNr5zhCNh9kyUjKeCzMKpZpoLwwyXppiq76Rz43rWM8dcqK0cYbluuoMPImP6+1G5XHDqQCjn8GF44QX83l4zaTlM8dLZs+boVCDbIvXApj1DgdvNkeXX8DlBJ/PmfMqUEgryjWE+gaIjphkwalDCW8+zkZcj+VNhOjEXJdchYm0+w5aXNTyvYdThICv5gd7Ds+p2Omil4E8zwwlO0UXnvMaXA2evNdF0pJ12mzA2LSy0NAu+wIUuF/clWdc44/NttPmDDIaU4whrnef8AuVcvLiQnBVNdOiQ0VjFXI6zySSv5/N02JL48LS/LCLURaIPPd4gRwWHyLGOaVVLr97Idg3FeMkU9HfjcHoeJkrzOLyLy5ucNYI9PAaaj9RrSAyimDW2duZNKH5K0V+X5EBmDTeyjq2+JuP1Mhs/R29slskBF/dnKVKH+unPRQ4ilyJzNYaFg+NpdIeD83qJ0rouunaKnBG7J7KmgHKsOW8MBsfBn5+H7m789nZmx8d5RWteFcVr7wsN/qhSDk9Gw37O4fEcuO2mZkGW3rXa58RDPif3avrE2vTeBed5MjX9dj5h0XbUPDTfCSfWEO+Pw/M+4++Oc4Z5RnWWkj/CiD9EPzNBPLzdw3tuP/vPRfqQeUVtclMdaJ3KrI//6jzzr4wwMjvOuF9CCn3UokDvFVZIoQDZLE4ux6jncbhQMOwUGvvL5QPCDuMcMDvfhqtOUWCcnoTHoc0OR/Yq+jco8p6P1keI179Jy2eEnayZeEVWKiw1iLfQMp8m/aZGH5lh1r9MVg0yqc7S5ZxnwCtSHHdxRWG0HeBAIdLncvMM9aZc79Lowx7eaJGisNNSKMrgmEX7/qIITVdQllGmjGsdvwl2OyjCLeAVj5FXB+mpnOV4TYyegos5mFASWXOW/EgvbWYhoU+w3EKkKZEf+9gn8zgrsmqCUbo563ZyNjbMxdkixYMe3jEZ11LFe/1EQ/mXFOz6jCwNnNGyx6CvACeUQUox5rqcSaWMUX+V7NNy7T+G/HoUrd4iX5omN6AovY0pDXD8M4FhJmG+93VA17SnedoDt1/OuF1iZPIsZ+mnX80yN63R4mscDZJ075GbWWjhmiYU6oxC2cQzi8AJKSWUJca30ppOz+OoJ4H5hVVc6/cg7D1/HfbVDf4xmL4Mp9YGpz79QXxkIecjhPJePwQUyggZXpyMty8z2jjOWG1BCBRP7Bihmu7ly6CWbVHKmtFoeV5kVX2o9pfURpYFa2hH9wYnno2ajWQrrglONCsuf/eiREcWQE2Cmhbx/E4AzqJxr9ZvVL459rnf5MkPZ8mGftOgnau+jh8WiuZjhddP2j6w6y8L8uhiwpCU/D1kB47KhffDB9Fff5GfkOrGV55xibQat3KjnG59H31Gr0/Z58eDE/vmqFe3/T6c4/thqyg4BbvOCxHKs8V6i3cwPAUnaA7bAsIrylSuYzHhmftz9keULtuJhOOGu/xe/UVLMuX5yxo9r9HnbP/Zq4x/rT5NUNZ+Do2OufAUYEg5Ue0kX4oLfMkGe9R18HHY/CW2Sh/ok5aXpU9bSm3a++03en/O9iOLOWnP2kZlyPX8mFm03wm77smI0bioJrBkPdjKMBLGwkLfr2qJ3lewIQNZRMoOHu3vevsM36Wf07Zf6T/qKlxPn9F+JyyLyvrD3MoicDy7I7HI8T4+xE/LlSI7LOGQkUhJ5fvX40GLClzp54TtV/q/avbrPVp0XTNWKIdxqivACRcjOzH5AQeMCjvf7kib1QIXl7Dd9fYZLmjQzrXN9h9a6NdDjUubrFcKecevRjmmONVGzqauMrnrbSY1Z/u4XsF5tXv7LGsNf8gfTFyqCfvCrMNScLCCKFzI1DUmd70Dz9td+ajaxfcY74OC0xNR5SwFJ293I7dE5mg+eHu/JsDvo//oc9NWuKciB9PK6ixmhaZvL/p8dC2qsvUfYH9hs78aat7zUUEfhiSux6a5nnYdzuvvtK/l+r4mDr/NwfkDbcuu+f8C6ECxO1ex688AAAAASUVORK5CYII='

my_barcodec = barcode.get_barcode_class("code39")

space_dict = {'LittleMS': 2.5,
              "MS": 5.0,
              "RS": 13.0,
              "no value": 0.0,
              "Art Rack": 0.0,
              "Card Cabinet": 0.0,
              "Electronic records": 0.0,
              "GemTrac": 0.0,
              "Library Materials": 0.0,
              "Map drawer": 0.0,
              "Narrow Width": 28.0,
              "Offsite storage": 0.0,
              "OS Deep Shelving": 0.0,
              "OS Narrow Width": 0.0,
              "OS Standard Width": 0.0,
              "Standard Width": 40.0,
              "Tall Volume Narrow": 0.0,
              "Tall Volume Standard": 0.0,
              "Top of Shelf": 12.0,
              "Unavailable for standard use": 0.0}
eligible_list = ['RS', 'MS', 'LittleMS', 'no value']

def create_directory(filename):
    if not os.path.exists(os.path.dirname(filename)):
        try:
            os.makedirs(os.path.dirname(filename), exist_ok=True)
        except OSError as exc:
            if exc.errno != errno.EEXIST:
                SG.popup_error_with_traceback("Error creating report directory", exc)

def make_dict_from_config(config_section):
    if values['-config_file-'] != "":
        my_config = configparser.ConfigParser()
        my_config.optionxform = lambda option: option
        my_config.read(values['-config_file-'])
        config_dict = {}
        for item in my_config[config_section].items():
            #see if you can make this a number, if not store as a text-based value
            try:
                config_dict[item[0]] = float(item[1])
            except:
                config_dict[item[0]] = item[1]
        return config_dict
    else:
        window['-OUTPUT-'].update("need to give a filepath to config file\n", append=True)
        return

def make_list_from_config(config_section):
    if values['-config_file-'] != "":
        my_config = configparser.ConfigParser()
        my_config.optionxform = lambda option: option
        my_config.read(values['-config_file-'])
        config_list = []
        for item in my_config[config_section].items():
            config_list.append(item[0])
        config_list.sort()
        return config_list
    else:
        window['-OUTPUT-'].update("need to give a filepath to config file\n", append=True)

default_location = {'jsonmodel_type': 'container_location',
                    'ref': 'something',
                    'start_date': '2026-05-11',
                    'status': 'current'}

global_header = {'.': "Shelf list", "style": "title2", "outline": {'level': 1, 'text': 'Shelf list'}}
pdf_style = {'margin_bottom': 8, 'text-align': 'j'}
pdf_formats = {'title': {'b': 1, 's': 13, 'text_align': 'c'}, 'title2': {'b': 2, 's': 13, 'text_align': 'l'}, 'notes': {'s': 10, 'text_align': 'l', 'margin_left': 20}}
document_header = {'x': 'left', 'y': 20, 'height': 'top', 'style': {'text_align': 'r'}, 'content': [{'.b': 'Shelf list'}]}
document_footer = {'x': 'left', 'y': 800, 'height': 'bottom', 'style': {'text_align': 'r'}, 'content': [{'.': ['Page ', {'var': '$page'}]}]}
document_perPage = [{'pages': '1:1000:2', 'style': {'margin': [60, 100, 60, 60]}},
{'pages': '0:1000:2', 'style': {'margin': [60, 60, 60, 100]}},
{'pages': '0:4:2', 'running_sections': {'include': ['header', 'footer']}}]
#to calculate storage on a single shelf
def storage_shelf(item):
    aggregate = 0
    space_dict = {'LittleMS': 2.5,
                  "MS": 5.0,
                  "RS": 13.0,
                  "no value": 0.0,
                  "Art Rack": 0.0,
                  "Card Cabinet": 0.0,
                  "Electronic records": 0.0,
                  "GemTrac": 0.0,
                  "Library Materials": 0.0,
                  "Map drawer": 0.0,
                  "Narrow Width": 28.0,
                  "Offsite storage": 0.0,
                  "OS Deep Shelving": 0.0,
                  "OS Narrow Width": 0.0,
                  "OS Standard Width": 0.0,
                  "Standard Width": 40.0,
                  "Tall Volume Narrow": 0.0,
                  "Tall Volume Standard": 0.0,
                  "Top of Shelf": 12.0,
                  "Unavailable for standard use": 0.0}
    storage_eligible_list = ['RS', 'MS', 'LittleMS', 'no value', "Standard Width", "Narrow Width"]
    if values['-config_use-'] is True:
        storage_eligible_list = make_list_from_config("storage_eligible_list")
        space_dict = make_dict_from_config("space_dictionary")
    if item['location_profile'] == "no value":
        item['location_profile'] = "Standard Width"
    if item['location_profile'] in storage_eligible_list:
        outlier = False
        space = space_dict[item['location_profile']]
        for container in item['top_containers']:
            if container["containers_container_profile"] in storage_eligible_list:
                space = space - space_dict[container["containers_container_profile"]]
            else:
                outlier = True
        if outlier is True:
            return "\tUnable to calculate free space\n"
        if outlier is False:
            if space >= 2.5:
                return f"\tAvailable space {str(space)} linear inches.\n"
            else:
                return ""
    else:
        return ""

#to manipulate data and calculate available storage
def storage_space(location_dictionary, min_width):
    eligible_list = ['RS', 'MS', 'LittleMS', 'no value']
    space_dict = {'LittleMS': 2.5,
                  "MS": 5.0,
                  "RS": 13.0,
                  "no value": 0.0,
                  "Art Rack": 0.0,
                  "Card Cabinet": 0.0,
                  "Electronic records": 0.0,
                  "GemTrac": 0.0,
                  "Library Materials": 0.0,
                  "Map drawer": 0.0,
                  "Narrow Width": 28.0,
                  "Offsite storage": 0.0,
                  "OS Deep Shelving": 0.0,
                  "OS Narrow Width": 0.0,
                  "OS Standard Width": 0.0,
                  "Standard Width": 40.0,
                  "Tall Volume Narrow": 0.0,
                  "Tall Volume Standard": 0.0,
                  "Top of Shelf": 12.0,
                  "Unavailable for standard use": 0.0}
    if values['-config_use-'] is True:
        eligible_list = make_list_from_config("eligible_list")
        space_dict = make_dict_from_config("space_dictionary")
    new_space_dictionary = {}
    aggregate = 0
    for key in location_dictionary:
        location_in_room = location_dictionary[key]['location_in_room']
        if "Range" in location_in_room and "Section" in location_in_room and "Shelf" in location_in_room:
            location_profile = location_dictionary[key]['location_profile']
            if location_profile == "no value":
                location_profile = "Standard Width"
            try:
                space = space_dict[location_profile]
                eligible_flag = True
                for container in location_dictionary[key]['top_containers']:
                    if container['containers_container_profile'] in eligible_list:
                        space = space - space_dict[container['containers_container_profile']]
                    else:
                        eligible_flag = False
                if eligible_flag is True:
                    if space >= min_width:
                        #print(f"{location_dictionary[key]['room']}, {location_dictionary[key]['location_in_room']}: {space} linear inches")
                        new_space_dictionary[key] = location_dictionary[key]
                        aggregate += space
            except:
                window['-OUTPUT-'].update(f"trouble calculating storage at {key}\n", append=True)
    final_count = str(float(aggregate)/12)
    final_count = final_count.split(".")
    window['-OUTPUT-'].update(f"{final_count[0]}.{final_count[1][:2]} cubic ft. space available in stacks\n", append=True)
    return new_space_dictionary

def circulation(variables_dict, location_dict):
    if values['-SESSION_TOKEN-'] == "":
        window['-OUTPUT-'].update("log in and try again\n", append=True)
        return
    headers = {'X-ArchivesSpace-Session': variables_dict['-SESSION_TOKEN-']}
    window['-OUTPUT-'].update(f"{headers}\n", append=True)
    try:
        top_container = requests.get(f"{variables_dict['-API_URL-']}/repositories/2/find_by_id/top_containers", params={"barcode[]": variables_dict['-BOX_BARCODE-'], "resolve[]": "top_containers"}, headers=headers).json()
        print(top_container)
        top_container_URI = f"{variables_dict['-API_URL-']}{top_container['top_containers'][0]['ref']}"
        print(top_container_URI)
        top_container_data = top_container['top_containers'][0]['_resolved']
        listy = list(location_dict.keys())
        listy = listy[0]
        current_location = location_dict[listy]
        current_time = datetime.today().strftime('%Y-%m-%d')
        new_location = default_location
        new_location['ref'] = listy
        new_location['start_date'] = current_time
        new_location['note'] = ""
        top_container_data.pop("long_display_string")
        if "note" not in top_container_data['container_locations'][0].keys():
            top_container_data['container_locations'][0]['note'] = ""
        my_note = top_container_data['container_locations'][0]['note']
        if variables_dict['circulation'] == "reference":
            top_container_data['container_locations'][0]['note'] = f"{my_note}Circulated to reference on {current_time} by user {variables_dict['-API_USERNAME-']}.\n"
            top_container_data['container_locations'].append(new_location)
        if variables_dict['circulation'] == "checkout":
            top_container_data['internal_note'] = f"{my_note}Checked out to location {current_location['record_title']} by user {variables_dict['-API_USERNAME-']} on {current_time}.\n"
            top_container_data['container_locations'].append(new_location)
        if variables_dict['circulation'] == "return":
            new_location['note'] = f"{my_note}Container returned to {current_location['record_title']} by user {variables_dict['-API_USERNAME-']} on {current_time}.\n"
            top_container_data['container_locations'] = [new_location]
        if variables_dict['circulation'] == "transfer":
            new_location['note'] = f"{my_note}Container transferred to {current_location['record_title']} by user {variables_dict['-API_USERNAME-']} on {current_time}.\n"
            top_container_data['container_locations'] = [new_location]
        response = requests.post(top_container_URI, json=top_container_data, headers=headers)
        window['-OUTPUT-'].update(f"{response.status_code}\n", append=True)
        return response.status_code
    except:
        window['-OUTPUT-'].update(f"trouble updating the location of this container, try doing it manually\n", append=True)
        return

#to take a single dataframe row and convert it to a dictionary. used in tandem with dict_converter
def row_converter(row, listy):
    count = 1
    pictionary = {}
    pictionary['Index'] = row[0]
    for item in listy:
        pictionary[item] = str(row[count])
        count += 1
    return pictionary

#to log into the ArchivesSpace system and generate an access token for running api-based updates
def runner(variables_dict):
    headers = requests.post(f"{variables_dict['-API_URL-']}/users/{variables_dict['-API_USERNAME-']}/login", params={"password": variables_dict['-API_PASSWORD-']}).json()
    window['-OUTPUT-'].update(f"{headers}\n", append=True)
    window['-SESSION_TOKEN-'].update(headers['session'])
    window['-OUTPUT-'].update(f"{headers}\n", append=True)

#to take a loaded spreadsheet and convert it to a set of dictionaries for further manipulatoin/use
def dict_converter(dataframe):
    location_building = []
    location_floor = []
    location_room = []
    location_range = []
    location_section = []
    location_shelf = []
    location_dictionary = {}
    item_dictionary = {}
    item_barcode_dictionary = {}
    listy = dataframe.columns
    for row in dataframe.itertuples():
        pictionary = row_converter(row, listy)
        if pictionary['location_url'] not in location_dictionary:
            location_dictionary[pictionary['location_url']] = {"top_containers": []}
        location_dictionary[pictionary['location_url']]['record_title'] = pictionary['record_title']
        location_dictionary[pictionary['location_url']]['building'] = pictionary['building']
        location_dictionary[pictionary['location_url']]['floor'] = pictionary['floor']
        location_dictionary[pictionary['location_url']]['room'] = pictionary['room']
        location_dictionary[pictionary['location_url']]['location_barcode'] = pictionary['location_barcode']
        location_dictionary[pictionary['location_url']]['location_in_room'] = pictionary['location_in_room']
        location_dictionary[pictionary['location_url']]['location_profile'] = pictionary['location_profile']
        minidict = {'containers_top_container_indicator': pictionary['containers_top_container_indicator'],
                    'containers_top_container_barcode': pictionary['containers_top_container_barcode'],
                    'containers_container_profile': pictionary['containers_container_profile']}
        location_dictionary[pictionary['location_url']]['top_containers'].append(minidict)
        my_set = pictionary['location_in_room'].split(", ")
        if pictionary['containers_top_container_barcode'] != "":
            item_barcode_dictionary[minidict['containers_top_container_barcode']] = {
                "indicator": minidict['containers_top_container_indicator'],
                "container_profile": minidict['containers_container_profile']}
        item_dictionary[minidict['containers_top_container_indicator']] = {
            "barcode": minidict['containers_top_container_barcode'],
            "container_profile": minidict['containers_container_profile']}
    for key in location_dictionary.keys():
        location_building.append(location_dictionary[key]['building'])
        location_floor.append(location_dictionary[key]['floor'])
        location_room.append(location_dictionary[key]['room'])
        my_set = location_dictionary[key]['location_in_room'].split(", ")
        location_range.append(my_set[0])
        location_section.append(my_set[1])
        location_shelf.append(my_set[2])
    location_building = list(set(location_building))
    location_building.sort()
    if values['-FLOOR-'] == "":
        location_floor = list(set(location_floor))
        location_floor.append("")
        location_floor.sort()
        window['-FLOOR-'].update(values=location_floor, size=(25,5))
    if values['-FLOOR2-'] == "":
        location_floor = list(set(location_floor))
        location_floor.append("")
        location_floor.sort()
        window['-FLOOR2-'].update(values=location_floor, size=(25,5))
    if values['-FLOOR3-'] == "":
        location_floor = list(set(location_floor))
        location_floor.sort()
        window['-FLOOR3-'].update(values=location_floor, size=(25,5))
        window['-FLOOR4-'].update(values=location_floor, size=(25,5))
        window['-FLOOR5-'].update(values=location_floor, size=(25,5))
        window['-FLOOR7-'].update(values=location_floor, size=(25,5))
        window['-FLOOR8-'].update(values=location_floor, size=(25,5))
    if values['-ROOM-'] == "":
        location_room = list(set(location_room))
        location_room.append("")
        location_room.sort()
        window['-ROOM-'].update(values=location_room, size=(25,5))
    if values['-ROOM2-'] == "":
        location_room = list(set(location_room))
        location_room.append("")
        location_room.sort()
        window['-ROOM2-'].update(values=location_room, size=(25,5))
    if values['-ROOM3-'] == "":
        location_room = list(set(location_room))
        location_room.sort()
        window['-ROOM3-'].update(values=location_floor, size=(25,5))
        window['-ROOM4-'].update(values=location_floor, size=(25,5))
        window['-ROOM5-'].update(values=location_floor, size=(25,5))
        window['-ROOM7-'].update(values=location_floor, size=(25,5))
        window['-ROOM8-'].update(values=location_floor, size=(25,5))
    if values['-RANGE_START-'] == "":
        location_range = list(set(location_range))
        location_range.append("")
        location_range.sort()
        window['-RANGE_START-'].update(values=location_range, size=(25,5))
        window['-RANGE_END-'].update(values=location_range, size=(25,5))
    if values['-RANGE-'] == "":
        location_range = list(set(location_range))
        location_range.append("")
        location_range.sort()
        window['-RANGE-'].update(values=location_range, size=(25,5))
    if values['-RANGE3-'] == "":
        location_range = list(set(location_range))
        location_range.sort()
        window['-RANGE3-'].update(values=location_range, size=(25,5))
        window['-RANGE4-'].update(values=location_range, size=(25,5))
        window['-RANGE5-'].update(values=location_range, size=(25,5))
        window['-RANGE6-'].update(values=location_range, size=(25,5))
        window['-RANGE7-'].update(values=location_range, size=(25,5))
        window['-RANGE8-'].update(values=location_range, size=(25,5))
        window['-RANGE9-'].update(values=location_range, size=(25,5))
    if values['-SECTION_START-'] == "":
        location_section = list(set(location_section))
        location_section.append("")
        location_section.sort()
        window['-SECTION_START-'].update(values=location_section, size=(25,5))
        window['-SECTION_END-'].update(values=location_section, size=(25,5))
    if values['-SECTION-'] == "":
        location_section = list(set(location_section))
        location_section.append("")
        location_section.sort()
        window['-SECTION-'].update(values=location_section, size=(25,5))
    if values['-SECTION3-'] == "":
        location_range = list(set(location_range))
        location_range.sort()
        window['-SECTION3-'].update(values=location_section, size=(25,5))
        window['-SECTION4-'].update(values=location_section, size=(25,5))
        window['-SECTION5-'].update(values=location_section, size=(25,5))
        window['-SECTION6-'].update(values=location_section, size=(25,5))
        window['-SECTION7-'].update(values=location_section, size=(25,5))
        window['-SECTION8-'].update(values=location_section, size=(25,5))
        window['-SECTION9-'].update(values=location_section, size=(25,5))
    if values['-SHELF_START-'] == "":
        location_shelf = list(set(location_shelf))
        location_shelf.append("")
        location_shelf.sort()
        window['-SHELF_START-'].update(values=location_shelf, size=(25,5))
        window['-SHELF_END-'].update(values=location_shelf, size=(25,5))
    if values['-SHELF-'] == "":
        location_shelf = list(set(location_shelf))
        location_shelf.append("")
        location_shelf.sort()
        window['-SHELF-'].update(values=location_shelf, size=(25,5))
    if values['-SHELF3-'] == "":
        location_shelf = list(set(location_shelf))
        location_shelf.sort()
        window['-SHELF3-'].update(values=location_shelf, size=(25,5))
        window['-SHELF5-'].update(values=location_shelf, size=(25,5))
        window['-SHELF6-'].update(values=location_shelf, size=(25,5))
        window['-SHELF7-'].update(values=location_shelf, size=(25,5))
        window['-SHELF8-'].update(values=location_shelf, size=(25,5))
        window['-SHELF9-'].update(values=location_shelf, size=(25,5))
    return location_dictionary, item_dictionary, item_barcode_dictionary

SG.theme("Purple")
bottom_left_layout = [
    [
        SG.Push(),
        SG.Text("General Dialog box"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Multiline(default_text="Dialog box for tasks as they go\n", size=(45, 9), auto_refresh=True, key="-OUTPUT-", autoscroll=True, border_width=5, reroute_stdout=True, background_color="PeachPuff2"),
        SG.Push(),
    ]
]
bottom_middle_layout = [
    [
        SG.Push(),
        SG.Text("Inventory details"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Multiline(default_text="Inventory details\n", size=(45, 9), auto_refresh=True, key="-INVENTORY_OUTPUT-", autoscroll=True, border_width=5, background_color="PeachPuff2"),
        SG.Push()
    ],

]

admin_layout = [
    [
        SG.Push(),
        SG.Text("Administrative details", font=("Calibri", 18), text_color="dark green"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Text("REQUIRED for updating/editing information", text_color="dark red"),
    ],
    [
        SG.Checkbox("Enable edit", key="-ENABLE_EDIT-", enable_events=True),
        SG.Push(),
    ],
    [
        SG.Push(),
        SG.Text("ArchivesSpace API address:", key="-ADDRESS-"),
        SG.Input(size=(50, 1), key="-API_URL-", default_text="enter api address here")
    ],
    [
        SG.Push(),
        SG.Text("ArchivesSpace username:", key="-USERNAME-"),
        SG.Input(size=(50, 1), key="-API_USERNAME-")
    ],
    [
        SG.Push(),
        SG.Text("ArchivesSpace password:", key="-PASSWORD-"),
        SG.Input(size=(50, 1), key="-API_PASSWORD-", password_char="#")
    ],
    [
        SG.Push(),
        SG.Button("Test Login", size=(8, 1), key="-TEST_LOGIN-"),
        SG.Push()
    ],
]

circulation_layout = [
    [
        SG.Push(),
        SG.Text("Circulation management", font=("Calibri", 18), text_color="dark green"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Text("You MUST Login In to the ArchivesSpace API and check enable edit for circulation to work", text_color="dark red"),
    ],
    [
        SG.Push(),
        SG.Text("Container barcode: ", key="-BOX_BARCODE_TEXT-"),
        SG.In("", key="-BOX_BARCODE-", enable_events=True),
    ],
    [
        SG.Push(),
        SG.Text("New Location barcode: ", key="-CIRCULATION_LOCATION_TEXT-"),
        SG.In("", key="-CIRCULATION_LOCATION-", enable_events=True),
    ],
    [
        SG.Push(),
        SG.Button("Circulate Container", size=(50, 1), enable_events=True, key="-CIRCULATE_CONTAINER-"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Radio("Checkout to reference", key="-REFERENCE_CHECKOUT-", group_id="-circulation-"),
        SG.Radio("Checkout", key="-CHECKOUT-", group_id="-circulation-"),
        SG.Radio("Return", key="-RETURN-", group_id="-circulation-"),
        SG.Radio("Transfer", key="-TRANSFER-", group_id="-circulation-"),
        SG.Push()
    ],
]

inventory_layout = [
    [
        SG.Push(),
        SG.Text("Inventory Management", font=("Calibri", 18), text_color="dark green"),
        SG.Push()
    ],
    [
        SG.Text("For working with location coordinates, first filter by Floor/Room", text_color="Red", key="-FILTER_WARNING-", enable_events=True),
        SG.Push(),
        SG.Text(" ", key="-INVENTORY_RANGE_START-", enable_events=True),
        SG.Button("Filter by Floor/Room", key="-filter_coordinates_inventory-", enable_events=True),
        SG.Text("Floor: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-FLOOR2-", enable_events=True, size=(25,5)),
        SG.Text("Room: ", enable_events=True),
        SG.Combo(values=[''], default_value="", key="-ROOM2-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Text("Range: ", enable_events=True),
        SG.Combo(values=[''], key="-RANGE_START-", enable_events=True, size=(25,5)),
        SG.Text("Section: ", enable_events=True),
        SG.Combo(values=[''], key="-SECTION_START-", enable_events=True, size=(25,5)),
        SG.Text("Shelf: ", enable_events=True),
        SG.Combo(values=[''], key="-SHELF_START-", enable_events=True, size=(25,5)),
        #SG.Push()
    ],
    [
        SG.Checkbox("Whole room", key="-WHOLE_ROOM-", enable_events=True),
        SG.Button("Generate Shelf list", key="-SHELF_LIST-"),
        SG.Push(),
        SG.Text("Range end"),
        SG.Text("Range: "),
        SG.Combo(values=[''], key="-RANGE_END-", size=(25,5)),
        SG.Text("Section: "),
        SG.Combo(values=[''], default_value='', key="-SECTION_END-", size=(25,5)),
        SG.Text("Shelf: "),
        SG.Combo(values=[''], key="-SHELF_END-", size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Checkbox("Also generate PDF", key="-GEN_PDF-", enable_events=True),
        SG.Checkbox("Also generate spreadsheet", key="-GEN_DF-", enable_events=True),
    ],
    [
        SG.Text("Inventory range uses auto incrementing and cannot handle large numbers or text by default, include options below include EVERYTHING of that type\nUse Include Bonus for Bonus shelving, Include North/South/East/West for ranges against walls, Include 'atypical' to include locations", key="-WARNING-", visible=False, enable_events=True, text_color="red"),
    ],
    [
        SG.Push(),
        SG.Checkbox("Include Bonus shelving", key="-INCL_BONUS-", enable_events=True),
        SG.Checkbox("Include North/South/East/West", key="-INCL_DIRECTIONS-", enable_events=True),
        SG.Checkbox("Include atypical", key="-ATYPICAL-", enable_events=True),
    ],
    [
        SG.Push(),
        SG.Text("Need space for: ", key="-INCHES_TEXT-"),
        SG.Push(),
        SG.Text("RS:"),
        SG.In("", key="-INCHES_RS-"),
        SG.Text("MS:"),
        SG.In("", key="-INCHES_MS-"),
        SG.Text("LittleMS:"),
        SG.In("", key="-INCHES_LittleMS-"),
    ],
    [
        SG.Button("Calculate available Storage", key="-CALCULATE_STORAGE-"),
        SG.Push(),
        SG.Button("Find me storage", key="-FIND_ME_STORAGE-"),
    ],
]

container_layout = [
    [
        SG.Push(),
        SG.Text("Container Search/Collection-Specific Shelf List", font=("Calibri", 18), text_color="dark green"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Text("Search by prefix (i.e. 2013/002 or 2-22/", key="-CONTAINER_SEARCH_TEXT-"),
        SG.In("", key="-CONTAINER_SEARCH-"),
        SG.Button("Find me", key="-FIND_ME1-"),
    ],
    [
        SG.Push(),
        SG.Text("Search by TX#", key="-TX_TEXT-"),
        SG.In("", key="-TX-"),
        SG.Button("Find me", key="-FIND_ME2-"),
    ],
]

reshelving_layout = [
    [
        SG.Push(),
        SG.Text("Individual Shelf listing/Individual Container location search", font=("Calibri", 18), text_color="dark green"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Text("Location URI: ", key="-LOCATION_URI_TEXT-", enable_events=True),
        SG.Input(size=(50, 1), key="-LOCATION_URI-", readonly=True, disabled_readonly_background_color="PeachPuff2"),
    ],
    [
        SG.Push(),
        SG.Text("Location Profile: ", key="-LOCATION_PROFILE_TEXT-", enable_events=True),
        SG.Input(size=(50, 1), enable_events=True, key="-LOCATION_PROFILE-", readonly=True, disabled_readonly_background_color="PeachPuff2"),
    ],
    [
        SG.Push(),
        SG.Text("You MUST Login In to the ArchivesSpace API and check enable edit for Updates to work", text_color="dark red"),
    ],
    [
        SG.Push(),
        SG.Text("Updated location profile to...?", key="-LOCATION_PROFILE_TEXT-", enable_events=True),
        SG.Combo(values=["", "GemTrac", "Narrow Width", "Standard Width"], key="-LOCATION_PROFILE_DROP-", enable_events=True),
        SG.Button("Update location profile", size=(19, 1), key="-LOCATION_PROFILE_BUTTON-", enable_events=True),
    ],
    [
        SG.Push(),
        SG.Text("Location barcode: ", key="-LOCATION_BARCODE_TEXT-", enable_events=True),
        SG.Input(size=(50, 1), enable_events=True, key="-LOCATION_BARCODE-", disabled_readonly_background_color="PeachPuff2"),
        SG.Button("Update location barcode", key="-LOCATION_BARCODE_BUTTON-", size=(19, 1), enable_events=True),
    ],
    [
        SG.Push(),
        SG.Text("Containers at location: ", key="-TOP_CONTAINERS_TEXT-", enable_events=True),
        SG.Combo(values=[""], default_value="", key="-TOP_CONTAINERS-", enable_events=True, size=(15, 5)),
        SG.Text("Container barcode: ", key="-TOP_CONTAINER_BARCODE_TEXT-", enable_events=True),
        SG.Input(size=(50, 1), enable_events=True, key="-TOP_CONTAINER_BARCODE-", disabled_readonly_background_color="PeachPuff2"),
        SG.Button("Update container barcode", key="-TOP_CONTAINER_BARCODE_BUTTON-", size=(19, 1), enable_events=True),
    ],
    [
        SG.Text("For working with location coordinates, first filter by Floor/Room", text_color="DarkRed", key="-FILTER_WARNING-", enable_events=True),
        SG.Push(),
        SG.Text(" ", key="-INVENTORY_RANGE_START-", enable_events=True),
        SG.Text("Floor: ", key="-FLOOR_KEY-", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-FLOOR-", enable_events=True, size=(25,5)),
        SG.Text("Room: ", key="-ROOM_KEY-", enable_events=True),
        SG.Combo(values=[''], default_value="", key="-ROOM-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Text("Range: ", key="-RANGE_TEXT-", enable_events=True),
        SG.Combo(values=[''], key="-RANGE-", enable_events=True, size=(25,5)),
        SG.Text("Section: ", key="-SECTION_TEXT-", enable_events=True),
        SG.Combo(values=[''], key="-SECTION-", enable_events=True, size=(25,5)),
        SG.Text("Shelf: ", key="-SHELF_TEXT-", enable_events=True),
        SG.Combo(values=[''], key="-SHELF-", enable_events=True, size=(25,5)),
        #SG.Push()
    ],
    [
        SG.Push(),
        SG.Button("Filter By Location Coordinates", size=(25, 1), tooltip="use to filter locations based on stacks coordinates.\n\nCan be used multiple times to refine results\n\nto limit number of range/section/shelf options, search first by room/floor and refine from there"),
        SG.Push(),
        SG.Button("Filter by Location Barcode", size=(25, 1), tooltip="use to find location inventory data by searching the barcode.\n\nrequires full spreadsheet to be loaded"),
        SG.Push(),
        SG.Button("Filter by Container Barcode", size=(25, 1), tooltip="use to find where a container is supposed to go based on its barcode.\n\nrequires full spreadsheet to be loaded"),
        SG.Push(),
    ],
]
barcode_shelves_shelf = [
    [
        SG.Push(),
        SG.Text("Single shelf"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Button("Filter by Floor/Room", key='-barcode_shelves_shelf_filter-'),
        SG.Text("Floor:"),
        SG.Combo(values=[''], default_value='', key="-FLOOR3-", enable_events=True, size=(25,5)),
        SG.Text("Room:"),
        SG.Combo(values=[''], default_value='', key="-ROOM3-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Text("Range: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-RANGE3-", enable_events=True, size=(25,5)),
        SG.Text("Section: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SECTION3-", enable_events=True, size=(25,5)),
        SG.Text("Shelf: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SHELF3-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Button("Generate Single Shelf Barcode", key='-barcode_shelves_shelf_generate-'),
        SG.Push()
    ]
]
barcode_shelves_section = [
    [
        SG.Push(),
        SG.Text("Single Section"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Button("Filter by Floor/Room", key='-barcode_shelves_section_filter-'),
        SG.Text("Floor:"),
        SG.Combo(values=[''], default_value='', key="-FLOOR4-", enable_events=True, size=(25,5)),
        SG.Text("Room:"),
        SG.Combo(values=[''], default_value='', key="-ROOM4-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Text("Range: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-RANGE4-", enable_events=True, size=(25,5)),
        SG.Text("Section: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SECTION4-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Button("Generate Single Section Barcodes", key='-barcode_shelves_section_generate-'),
        SG.Push()
    ]
]
barcode_shelves_range = [
    [
        SG.Push(),
        SG.Text("Range of Shelves"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Button("Filter by Floor/Room", key='-barcode_shelves_range_filter-'),
        SG.Text("Floor:"),
        SG.Combo(values=[''], default_value='', key="-FLOOR5-", enable_events=True, size=(25,5)),
        SG.Text("Room:"),
        SG.Combo(values=[''], default_value='', key="-ROOM5-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Text("Beginning of Selection"),
        SG.Push(),
        SG.Text("Range: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-RANGE5-", enable_events=True, size=(25,5)),
        SG.Text("Section: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SECTION5-", enable_events=True, size=(25,5)),
        SG.Text("Shelf: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SHELF5-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Text("Ending of Selection"),
        SG.Push(),
        SG.Text("Range: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-RANGE6-", enable_events=True, size=(25, 5)),
        SG.Text("Section: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SECTION6-", enable_events=True, size=(25, 5)),
        SG.Text("Shelf: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SHELF6-", enable_events=True, size=(25, 5)),
    ],
    [
        SG.Push(),
        SG.Button("Generate Range of Barcodes", key='-barcode_shelves_range_generate-'),
        SG.Push()
    ]
]

barcode_shelves = [
    [
        SG.Push(),
        SG.Text("Generate Barcode for shelves"),
        SG.Push()
    ],
    [
        SG.TabGroup([
            [
                SG.Tab("Single shelf", barcode_shelves_shelf),
                SG.Tab("Single Section", barcode_shelves_section),
                SG.Tab("Range of Shelves", barcode_shelves_range),
            ]
        ])
    ]
]
barcode_containers_shelf = [
    [
        SG.Push(),
        SG.Text("Container barcodes by shelf"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Button("Filter by Floor/Room", key='-barcode_containers_shelf_filter-'),
        SG.Text("Floor:"),
        SG.Combo(values=[''], default_value='', key="-FLOOR7-", enable_events=True, size=(25,5)),
        SG.Text("Room:"),
        SG.Combo(values=[''], default_value='', key="-ROOM7-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Text("Range: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-RANGE7-", enable_events=True, size=(25,5)),
        SG.Text("Section: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SECTION7-", enable_events=True, size=(25,5)),
        SG.Text("Shelf: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SHELF7-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Push(),
        SG.Button("Generate Shelf of Barcodes", key='-barcode_container_shelf_generate-'),
        SG.Push()
    ]
]
barcode_containers_range = [
    [
        SG.Push(),
        SG.Text("Container barcodes by range of shelves"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Button("Filter by Floor/Room", key='-barcode_containers_range_filter-'),
        SG.Text("Floor:"),
        SG.Combo(values=[''], default_value='', key="-FLOOR8-", enable_events=True, size=(25,5)),
        SG.Text("Room:"),
        SG.Combo(values=[''], default_value='', key="-ROOM8-", enable_events=True, size=(25,5)),
    ],
    [
        SG.Text("Beginning of Selection"),
        SG.Push(),
        SG.Text("Range: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-RANGE8-", enable_events=True, size=(25, 5)),
        SG.Text("Section: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SECTION8-", enable_events=True, size=(25, 5)),
        SG.Text("Shelf: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SHELF8-", enable_events=True, size=(25, 5)),
    ],
    [
        SG.Text("Ending of Selection"),
        SG.Push(),
        SG.Text("Range: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-RANGE9-", enable_events=True, size=(25, 5)),
        SG.Text("Section: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SECTION9-", enable_events=True, size=(25, 5)),
        SG.Text("Shelf: ", enable_events=True),
        SG.Combo(values=[''], default_value='', key="-SHELF9-", enable_events=True, size=(25, 5)),
    ],
    [
        SG.Push(),
        SG.Button("Generate range of containers barcodes", key='-barcode_containers_range_generate-'),
        SG.Push()
    ]
]
barcode_containers_txNumber = [
    [
        SG.Push(),
        SG.Text("Container barcodes by TX number or accession number (select one or more containers)"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Text("TX# or root identifier"),
        SG.Input("", key="-container_range_identifier-"),
        SG.Button("Pull matching containers", key='-container_txNumber_pull-'),
    ],
    [
        SG.Checkbox("Print all barcodes", key="-container_table_printall-"),
        SG.Push(),
        SG.Table(
            values=([["x", "y"]]),
            headings=['Container identifier', 'Barcode number'],
            justification='left',
            select_mode="extended",
            key="-container_table-",
        ),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Button("Generate barcode selection", key='-barcode_containers_txNumber_generate-'),
        SG.Push()
    ]
]
barcode_containers = [
    [
        SG.Push(),
        SG.Text("Generate Barcode for containers"),
        SG.Push()
    ],
    [
        SG.TabGroup([
            [
                SG.Tab("All containers on a single shelf", barcode_containers_shelf),
                SG.Tab("All Containers on range of shelves", barcode_containers_range),
                SG.Tab("Containers for a TX# or identifier", barcode_containers_txNumber)
            ]
        ])
    ]
]
barcode_manual = [
    [
        SG.Push(),
        SG.Text("Generate single barcode by manual entry"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Text("Text to convert to barcode"),
        SG.Input(size=(50, 1), enable_events=True, key="-barcode_manual-"),
        SG.Button("Generate barcode", key="-barcode_manual_generate-"),
    ],

]
barcode = [
    [
        SG.TabGroup([
            [
                SG.Tab("Generate Barcode labels for shelves", barcode_shelves),
                SG.Tab("Generate Barcode labels for containers", barcode_containers),
                SG.Tab("Generate Barcode manually", barcode_manual),
            ]
        ]),
        SG.Push()
    ],
    [
        SG.Text("Width of a bar in MM"),
        SG.Input(default_text="0.2", key="-image_width-"),
        SG.Text("Path to output folder"),
        SG.Input(size=(50, 1), enable_events=True, key="-barcode_graphic_folder-"),
        SG.FolderBrowse()
    ]
]

layout = [
    [
        SG.Push(),
        SG.Text("Inventory Management Dashboard", text_color="darkblue", font=("Arial", 14, "bold")),
        SG.Push(),
    ],
    [
        SG.Push(),
        SG.Text("Session Token:"),
        SG.Input("", key="-SESSION_TOKEN-", readonly=True, size=(65, 1), disabled_readonly_background_color="PeachPuff2"),
    ],
    [
        SG.Push(),
        SG.Text("REQUIRED", text_color="dark red"),
        SG.Text("Location holdings report spreadsheet: "),
        SG.In(size=(53, 1), enable_events=True, key="-LOCATIONS-"),
        SG.FileBrowse(size=(8, 1), file_types=(("comma-separate values", "*.csv"), ("excel spreadsheet", "*.xlsx")))
    ],
    [
        SG.Push(),
        SG.Checkbox("Use config file", key="-config_use-"),
        SG.In(size=(53, 1), enable_events=True, key="-config_file-"),
        SG.FileBrowse(size=(8, 1), file_types=(("config file", "*.cfg"), ("text file", "*.txt")))
    ],
    [
        SG.Push(),
        SG.Button("Load Spreadsheet"),
        SG.Push(),
        SG.Button("Reload Spreadsheet", tooltip="Reloads the spreadsheet to reset values, needs to be pressed twice to clear all values.\n\nalso unlocks some fields from read-only status"),
        SG.Push(),
    ],
    [
        SG.HorizontalSeparator()
    ],
    [
        SG.Push(),
        SG.TabGroup([
            [
                SG.Tab("Administrative Details", admin_layout),
                SG.Tab("Circulation", circulation_layout),
                SG.Tab("Inventory Management", inventory_layout),
                SG.Tab("Container search", container_layout),
                SG.Tab("Find where stuff goes", reshelving_layout),
                SG.Tab("Barcodes", barcode)
            ]
        ], key='-tab_group-', expand_x=True, expand_y=True),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Button("Close", size=(30, 1), tooltip="will close this program"),
        SG.Push()
    ],
    [
        SG.Push(),
        SG.Pane([SG.Column(bottom_left_layout), SG.Column(bottom_middle_layout)], orientation='h', expand_x=True, expand_y=True),
        SG.Push()
    ],
]

window = SG.Window(title="Inventory Management Dashboard",
                   layout=layout,
                   icon=my_icon64)

event, values = window.read()
while True:
    event, values = window.read()
    variables_dict = {}
    variables_dict["-API_URL-"] = values["-API_URL-"]
    variables_dict["-API_USERNAME-"] = values["-API_USERNAME-"]
    variables_dict["-API_PASSWORD-"] = values["-API_PASSWORD-"]
    variables_dict["-LOCATION_BARCODE-"] = values["-LOCATION_BARCODE-"]
    variables_dict['-TOP_CONTAINERS-'] = values["-TOP_CONTAINERS-"]
    variables_dict["-SESSION_TOKEN-"] = values["-SESSION_TOKEN-"]
    variables_dict['-BOX_BARCODE-'] = values['-BOX_BARCODE-']
    variables_dict['-CIRCULATION_LOCATION-'] = values['-CIRCULATION_LOCATION-']
    variables_dict['circulation'] = ""
    if values['-REFERENCE_CHECKOUT-'] is True:
        variables_dict['circulation'] = "reference"
    if values['-CHECKOUT-'] is True:
        variables_dict['circulation'] = "checkout"
    if values['-RETURN-'] is True:
        variables_dict['circulation'] = "return"
    if values['-TRANSFER-'] is True:
        variables_dict['circulation'] = "transfer"
    headers = {'SESSION': ''}
    location_key = ""
    if event == "-TEST_LOGIN-":
        try:
            headers = runner(variables_dict)
            print(headers)
        except:
            print("something is wrong, try again")
    #to load or relead spreadsheet data. written a little longer so that it returns fields to their native state rather 
    #than refined state
    if event == "Load Spreadsheet" or event == "Reload Spreadsheet":
        window['-LOCATION_PROFILE_DROP-'].update(values=[''])
        window['-FLOOR-'].update(values=[''])
        window['-FLOOR3-'].update(values=[''])
        window['-ROOM-'].update(values=[''])
        window['-ROOM3-'].update(values=[''])
        window['-RANGE-'].update(values=[''])
        window['-SECTION-'].update(values=[''])
        window['-SHELF-'].update(values=[''])
        window['-FLOOR2-'].update(values=[''])
        window['-ROOM2-'].update(values=[''])
        window['-RANGE_START-'].update(values=[''])
        window['-RANGE_END-'].update(values=[''])
        window['-SECTION_START-'].update(values=[''])
        window['-SECTION_END-'].update(values=[''])
        window['-SHELF_START-'].update(values=[''])
        window['-SHELF_END-'].update(values=[''])
        window['-TOP_CONTAINERS-'].update(values=[''], size=(15, 5))
        window['-LOCATION_URI-'].update("", readonly=True)
        window['-LOCATION_BARCODE-'].update("", readonly=False)
        window['-TOP_CONTAINER_BARCODE-'].update("", readonly=False)
        window['-LOCATION_PROFILE-'].update("")
        window['-LOCATION_PROFILE_DROP-'].update(values=["", "GemTrac", "Narrow Width", "Standard Width"])
        some_text = values['-LOCATIONS-']
        try:
            with open(some_text, "r", encoding="utf-8") as r:
                filedata = r.read()
                if not filedata.startswith("record"):
                    while not filedata.startswith("record"):
                        filedata = filedata[1:]
                    with open(some_text, "w") as w:
                        w.write(filedata)
                    w.close()
            inventory_data = PD.read_csv(values['-LOCATIONS-'], dtype=object)
            columns = ['containers_ils_item_id', 'containers_ils_holding_id', 'containers_records_linked_record_type', 'containers_records_identifier', 'containers_records_record_title']
            for item in columns:
                listy = inventory_data.columns
                if item in listy:
                    inventory_data = inventory_data.drop(columns=[item])
            inventory_data = inventory_data.drop_duplicates()
            inventory_data = inventory_data.fillna("no value")
            new_data_set = dict_converter(inventory_data)
            location_dictionary = new_data_set[0]
            item_dictionary = new_data_set[1]
            item_barcode_dictionary = new_data_set[2]
            window['-OUTPUT-'].update("spreadsheet loaded\n", append=True)
        except Exception as e:
            SG.popup_error_with_traceback("trouble loading spreadsheet, READ error message below to see if you can fix it.\n DID YOU REMOVE DIACRITICS FROM LOCATION HOLDINGS REPORT?", e)
            raise
    #to query spreadsheet by stacks coordinates. especially meant for times when no location barcode exists yet
    #can be iterable against floor/room. not iterable on range/section/shelf as those are a single field in the spreadsheet
    if event == "-CIRCULATE_CONTAINER-":
        if values['-CIRCULATION_LOCATION-'] == "" or values['-CIRCULATION_LOCATION-'] == "no value":
            window['-OUTPUT-'].update("no barcode provided\nEnter a location barcode and try again\n", append=True)
        else:
            if "inventory_data" in locals() or "inventory_data" in globals():
                new_inventory = inventory_data
                new_inventory = new_inventory[new_inventory['location_barcode'] == values['-CIRCULATION_LOCATION-']]
                new_data = dict_converter(new_inventory)
                window['-OUTPUT-'].update("filtered spreadsheet data to applicable items\n", append=True)
                location_dictionary = new_data[0]
                listy = list(location_dictionary.keys())
                print(listy)
                if len(listy) == 0:
                    window['-OUTPUT-'].update("no matching barcode, check that it is entered into the system\n", append=True)
                if len(listy) > 1:
                    window['-OUTPUT-'].update("more than 1 matching location barcode, manual update needed\n", append=True)
                if len(listy) == 1:
                    my_circulation = circulation(variables_dict, location_dictionary)
                    if my_circulation == 200:
                        barcode = values['-BOX_BARCODE-']
                        #listy = list(location_dictionary.keys())
                        listy = listy[0]
                        inventory_data.loc[inventory_data['containers_top_container_barcode'] == barcode, 'record_title'] = location_dictionary[listy]['record_title']
                        inventory_data.loc[inventory_data['containers_top_container_barcode'] == barcode, 'building'] = location_dictionary[listy]['building']
                        inventory_data.loc[inventory_data['containers_top_container_barcode'] == barcode, 'floor'] = location_dictionary[listy]['floor']
                        inventory_data.loc[inventory_data['containers_top_container_barcode'] == barcode, 'room'] = location_dictionary[listy]['room']
                        inventory_data.loc[inventory_data['containers_top_container_barcode'] == barcode, 'location_url'] = listy
                        inventory_data.loc[inventory_data['containers_top_container_barcode'] == barcode, 'location_profile'] = location_dictionary[listy]["location_profile"]
                        inventory_data.loc[inventory_data['containers_top_container_barcode'] == barcode, 'location_barcode'] = location_dictionary[listy]['location_barcode']
                        inventory_data.loc[inventory_data['containers_top_container_barcode'] == barcode, 'location_in_room'] = location_dictionary[listy]['location_in_room']
                        try:
                            writer = inventory_data.to_csv(values['-LOCATIONS-'], index=False)
                        except:
                            window['-OUTPUT-'].update("trouble updating spreadsheet, is it open? If so, update manually and close for further updates\n", append=True)
                    else:
                        window['-OUTPUT-'].update(f"something wrong with location update for box with barcode {values['-BOX_BARCODE-']}\n", append=True)
            else:
                window['-OUTPUT-'].update("load inventory spreadsheet to continue\n", append=True)
    if event == "-CALCULATE_STORAGE-":
        window['-OUTPUT-'].update("trial successful\n", append=True)
        if "inventory_data" in locals() or "inventory_data" in globals():
            new_inventory = inventory_data
            if values['-FLOOR2-'] != "":
                an_inventory = new_inventory['floor'].str.contains(values['-FLOOR2-'])
                new_inventory = new_inventory[an_inventory]
            if values['-ROOM2-'] != "":
                an_inventory = new_inventory['room'].str.contains(values['-ROOM2-'])
                new_inventory = new_inventory[an_inventory]
            new_data_set = dict_converter(new_inventory)
            location_dictionary = new_data_set[0]
            min_width = 2.5
            new_space_dictionary = storage_space(location_dictionary, min_width)
        else:
            print("fail")
            window['-OUTPUT-'].update("you need to load the spreadsheet first\n")
    if event == "-FIND_ME_STORAGE-":
        if values['-config_use-'] is True:
            eligible_list = make_list_from_config("eligible_list")
            space_dict = make_list_from_config("space_dictionary")
        new_inventory = inventory_data
        if values['-FLOOR2-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR2-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM2-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM2-'])
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        location_dictionary = new_data_set[0]
        math_text = float(values['-INCHES_RS-'])*13 + float(values['-INCHES_MS-'])*5 + float(values['-INCHES_LittleMS-'])*2.5
        window['-INCHES_TEXT-'].update(f"Need space for {math_text} linnear inches")
        min_width = 0
        if float(values['-INCHES_RS-']) != 0:
            min_width = 13
        elif float(values['-INCHES_MS-']) != 0:
            min_width = 5
        elif float(values['-INCHES_LittleMS-']) != 0:
            min_width = 2.5
        old_space_dictionary = storage_space(location_dictionary, min_width)
        contiguous = 0
        locations_list = []
        window['-OUTPUT-'].update("arranging locations to look through\n", append=True)
        for key in old_space_dictionary.keys():
            locations_list.append(old_space_dictionary[key]['location_in_room'])
        locations_list.sort()
        new_space_dictionary = {}
        for item in locations_list:
            for key in old_space_dictionary.keys():
                if item == old_space_dictionary[key]['location_in_room']:
                    new_space_dictionary[key] = old_space_dictionary[key]
                    window['-OUTPUT-'].update(".", append=True)
        window['-OUTPUT-'].update("\narrangement completed\n", append=True)
        starting_location = ""
        storage_list = "Available space at:\n"
        #starting_location = f"{new_space_dictionary[locations_list[0]]['floor']}, {new_space_dictionary[locations_list[0]]['room']}, {new_space_dictionary[locations_list[0]]['location_in_room']}"
        for key in new_space_dictionary.keys():
            current_location = f"{new_space_dictionary[key]['floor']}, {new_space_dictionary[key]['room']}, {new_space_dictionary[key]['location_in_room']}"
            if not starting_location == "":
                print(prior_location)
                tester = prior_location.split(", ")
                test1 = ""
                if tester[-1].startswith("Shelf"):
                    num1 = str(int(tester[-1].split(" ")[-1]) + 1)
                    while len(num1) < 2:
                        num1 = f"0{num1}"
                    num1 = f"Shelf {num1}"
                    test1 = prior_location.replace(tester[-1], num1)
                test2 = ""
                if tester[-2].startswith("Section") and not tester[-2].endswith("Bonus"):
                    num2 = str(int(tester[-2].split(" ")[-1]) + 1)
                    while len(num2) < 2:
                        num2 = f"0{num2}"
                    num2 = f"Section {num2}"
                    test2 = prior_location.replace(tester[-2], num2).replace(tester[-1], "Shelf 01")
                test3 = ""
                if tester[-3].startswith("Range"):
                    directions = ['North', 'South', 'East', 'West']
                    if not tester[-3].split(" ")[-1] in directions:
                        num3 = str(int(tester[-3].split(" ")[-1]) + 1)
                        while len(num3) < 2:
                            num3 = f"0{num3}"
                        num3 = f"Range {num3}"
                        test3 = prior_location.replace(tester[-3], num3).replace(tester[-2], "Section 01").replace(tester[-1], "Section 01")
                new_flag = True
                if current_location == test1 or current_location == test2 or current_location == test3:
                    new_flag = False
                if new_flag is True:
                    if contiguous >= float(math_text):
                        window['-INVENTORY_OUTPUT-'].update(f"{str(contiguous)} linear inches available starting at {starting_location}\n", append=True)
                        final_count = str(float(contiguous)/12).split(".")
                        storage_list = f"{storage_list}{str(contiguous)} linear inches ({final_count[0]}.{final_count[1][:2]} cubic ft.) available starting at {starting_location} thru {prior_location}\n"
                    starting_location = current_location
                    contiguous = 0
                prior_location = current_location
            else:
                starting_location = current_location
                prior_location = current_location
            '''
            contiguous_check = int(starting_line.split("/")[-1]) + 1
            if key != f"/locations/{str(contiguous_check)}":
                if contiguous >= int(values['-INCHES-']):
                    window['-INVENTORY_OUTPUT-'].update(f"{str(contiguous)} linear inches available starting at {starting_location}\n", append=True)
                    starting_location = f"{new_space_dictionary[key]['floor']}, {new_space_dictionary[key]['room']}, {new_space_dictionary[key]['location_in_room']}"
                    contiguous = 0
            starting_line = key
            '''
            location_in_room = new_space_dictionary[key]['location_in_room']
            if "Range" in location_in_room and "Section" in location_in_room and "Shelf" in location_in_room:
                location_profile = new_space_dictionary[key]['location_profile']
                if location_profile == "no value":
                    location_profile = "Standard Width"
                space = space_dict[location_profile]
                for container in location_dictionary[key]['top_containers']:
                    if container['containers_container_profile'] in eligible_list:
                        space = space - space_dict[container['containers_container_profile']]
                contiguous += space
        storage_list = f"{storage_list}To print this out copy text into a text editor"
        SG.popup_scrolled(storage_list, title="Available space at:", size=(100, 35), modal=True)
    if event == "-SHELF_LIST-":
        new_inventory = inventory_data
        if values['-FLOOR2-'] == "" and values['-ROOM2-'] == "":
            window['-OUTPUT-'].update("At minimum choose a floor or room\n", append=True)
        if values['-FLOOR2-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR2-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM2-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM2-'])
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        location_dictionary = new_data_set[0]
        locations_list = []
        for key in location_dictionary.keys():
            locations_list.append(location_dictionary[key]['location_in_room'])
        locations_list.sort()
        new_location_dictionary = {}
        for item in locations_list:
            for key in location_dictionary.keys():
                if item == location_dictionary[key]['location_in_room']:
                    new_location_dictionary[key] = location_dictionary[key]
        #swap newly arrange location
        location_dictionary = new_location_dictionary
        new_location_dictionary = 0
        new_location_dictionary = {}
        window['-OUTPUT-'].update("arranged selection in shelf order\n", append=True)
        if values['-WHOLE_ROOM-'] is True:
            window['-OUTPUT-'].update("compiling data based on whole room\n", append=True)
        if values['-WHOLE_ROOM-'] is False:
            option_list = []
            window['-OUTPUT-'].update("compiling data based on range of selected values\n", append=True)
            current = f"{values['-RANGE_START-']}, {values['-SECTION_START-']}, {values['-SHELF_START-']}"
            option_list.append(current)
            if values['-RANGE_START-'] != "" and values['-RANGE_END-'] != "":
                end = f"{values['-RANGE_END-']}, {values['-SECTION_END-']}, {values['-SHELF_END-']}"
                try:
                    range = int(values['-RANGE_START-'].split(" ")[-1])
                    end_range = int(values['-RANGE_END-'].split(" ")[-1])
                except ValueError as e:
                    SG.popup_error_with_traceback("Could not convert location coordinates into something processable. Use checkboxes to include oddball (including map drawers), directional and Bonus shelving!!!", e)
                    raise
                if "Range" not in values['-RANGE_START-'] or "Range" not in values['-RANGE_END-'] or "Section" not in values['-SECTION_START-'] or "Section" not in values['-SECTION_END-'] or "Shelf" not in values['-SHELF_START-'] or "Shelf" not in values['-SHELF_END-']:
                    window['-OUTPUT-'].update("This functionality is meant ONLY for numeric Range/Section/Shelf, for other types of shelving use the checkboxes below or use 'Whole room'")
                else:
                    if values['-SECTION_START-'] != "":
                        section = int(values['-SECTION_START-'].split(" ")[-1])
                    else:
                        section = 0
                    if values['-SHELF_START-'] != "":
                        shelf = int(values['-SHELF_START-'].split(" ")[-1])
                    else:
                        shelf = 0
                    if values['-SECTION_END-'] != "":
                        end_section = int(values['-SECTION_END-'].split(" ")[-1])
                    else:
                        end_section = 30
                    if values['-SHELF_END-'] != "":
                        end_shelf = int(values['-SHELF_END-'].split(" ")[-1])
                    else:
                        end_shelf = 20
                    while current != end:
                        new_current = ""
                        window['-OUTPUT-'].update(f"{current}\n", append=True)
                        if range == end_range:
                            new_range = str(range)
                            while len(new_range) < 2:
                                new_range = f"0{new_range}"
                            window['-OUTPUT-'].update("Range match\n", append=True)
                            if section == end_section:
                                new_section = str(section)
                                while len(new_section) < 2:
                                    new_section = f"0{new_section}"
                                window['-OUTPUT-'].update("Section match\n", append=True)
                                if shelf != end_shelf:
                                    shelf += 1
                                    new_shelf = str(shelf)
                                    while len(new_shelf) < 2:
                                        new_shelf = f"0{new_shelf}"
                                    new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                                    option_list.append(new_current)
                                    current = new_current
                                    new_current = ""
                            if section != end_section:
                                if shelf == 20:
                                    section += 1
                                    shelf = 0
                                if section == 30:
                                    range += 1
                                shelf += 1
                                new_range = str(range)
                                while len(new_range) < 2:
                                    new_range = f"0{new_range}"
                                new_section = str(section)
                                while len(new_section) < 2:
                                    new_section = f"0{new_section}"
                                new_shelf = str(shelf)
                                while len(new_shelf) < 2:
                                    new_shelf = f"0{new_shelf}"
                                new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                                option_list.append(new_current)
                                current = new_current
                                new_current = ""
                        if range != end_range:
                            if shelf == 20:
                                section += 1
                                shelf = 0
                            if section == 30:
                                range += 1
                                section = 0
                            shelf += 1
                            new_range = str(range)
                            while len(new_range) < 2:
                                new_range = f"0{new_range}"
                            new_section = str(section)
                            while len(new_section) < 2:
                                new_section = f"0{new_section}"
                            new_shelf = str(shelf)
                            while len(new_shelf) < 2:
                                new_shelf = f"0{new_shelf}"
                            new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                            option_list.append(new_current)
                            current = new_current
                            new_current = ""
            option_list.sort()
            for item in option_list:
                for key in location_dictionary.keys():
                    if item == location_dictionary[key]['location_in_room']:
                        new_location_dictionary[key] = location_dictionary[key]
                    if values['-INCL_BONUS-'] is True:
                        if "Bonus" in location_dictionary[key]['location_in_room']:
                            new_location_dictionary[key] = location_dictionary[key]
                    if values['-INCL_DIRECTIONS-'] is True:
                        dir_list = ["North", "South", "West", "East"]
                        for compass_direction in dir_list:
                            if compass_direction in location_dictionary[key]['location_in_room']:
                                new_location_dictionary[key] = location_dictionary[key]
                    if values['-ATYPICAL-'] is True:
                        dir_list = ["Cabinet", "Drawer", "TP", "Case", "OS deep shelving", "GemTrac"]
                        for oddball in dir_list:
                            if oddball in location_dictionary[key]['location_in_room']:
                                new_location_dictionary[key] = location_dictionary[key]
            #update sorting to handle any additions such as Bonus or directional shelving
            re_sort = []
            for key in new_location_dictionary.keys():
                re_sort.append(new_location_dictionary[key]['location_in_room'])
            re_sort.sort()
            location_dictionary = new_location_dictionary
            new_location_dictionary = {}
            for item in re_sort:
                for key in location_dictionary.keys():
                    if location_dictionary[key]['location_in_room'] == item:
                        new_location_dictionary[key] = location_dictionary[key]
            location_dictionary = new_location_dictionary
        print_string = ""
        for key in location_dictionary.keys():
            new_string = f"{location_dictionary[key]['floor']}, {location_dictionary[key]['room']}, {location_dictionary[key]['location_in_room']} ({location_dictionary[key]['location_profile']})\n"
            for container in location_dictionary[key]['top_containers']:
                if len(location_dictionary[key]['top_containers']) == 1 and container['containers_top_container_indicator'] == 'no value':
                    window['-OUTPUT-'].update("Nothing on shelf\n", append=True)
                    new_string = f"{new_string}\tNo holdings\n"
                else:
                    new_string = f"{new_string}\t{container['containers_top_container_indicator']}: {container['containers_container_profile']}\n"
            new_string = f"{new_string}{storage_shelf(location_dictionary[key])}"
            print_string = f"{print_string}{new_string}"
        if values['-GEN_PDF-'] is True:
            try:
                document = "something"
                document = {}
                document['style'] = pdf_style
                document['formats'] = pdf_formats
                document['running_sections'] = {'header': document_header, 'footer': document_footer}
                document['sections'] = []
                section1 = {}
                document['sections'].append(section1)
                section1['running_sections'] = ['footer']
                section1['content'] = content1 = []
                content1.append(global_header)
                content1.append(print_string)
                with open(f"inventory_of_{values['-ROOM2-']}.pdf", 'wb') as w:
                    build_pdf(document, w)
                w.close()
            except:
                window['-OUTPUT-'].update("trouble generating pdf\n", append=False)
        if values['-GEN_DF-'] is True:
            list_of_lists = []
            columns = ['in stacks', 'missing', 'coordinates', 'shelf type', 'container', 'container barcode',
                       'container type']
            for key in location_dictionary.keys():
                coordinates = f"{location_dictionary[key]['floor']}, {location_dictionary[key]['room']}, {location_dictionary[key]['location_in_room']}"
                shelf_type = location_dictionary[key]['location_profile']
                for container in location_dictionary[key]['top_containers']:
                    df1 = ["", "", coordinates, shelf_type, container['containers_top_container_indicator'], container['containers_top_container_barcode'], container['containers_container_profile']]
                    list_of_lists.append(df1)
            new_dataframe = PD.DataFrame(list_of_lists, columns=columns)
            writer = new_dataframe.to_excel(f"inventory_of_{values['-ROOM2-']}.xlsx", index=False)
        SG.popup_scrolled(print_string, title="Shelf inventory", size=(100, 35), modal=True)
        print("something")
    if event == "-filter_coordinates_inventory-":
        new_inventory = inventory_data
        if values['-FLOOR2-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR2-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM2-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM2-'])
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        location_dictionary = new_data_set[0]
        item_dictionary = new_data_set[1]
        item_barcode_dictionary = new_data_set[2]
        window['-OUTPUT-'].update("filtered by floor and/or room\n", append=True)
    if event == "Filter By Location Coordinates":
        aggregated = f"{values['-RANGE-']}, {values['-SECTION-']}, {values['-SHELF-']}"
        window['-TOP_CONTAINER_BARCODE-'].update("", readonly=False)
        new_inventory = inventory_data
        if values['-FLOOR-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM-'])
            new_inventory = new_inventory[an_inventory]
        if aggregated != ", , ":
            an_inventory = new_inventory['location_in_room'].str.contains(aggregated)
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        location_dictionary = new_data_set[0]
        item_dictionary = new_data_set[1]
        item_barcode_dictionary = new_data_set[2]
        if len(location_dictionary) > 1:
            window['-OUTPUT-'].update(f"filtered down to {len(location_dictionary)} shelves\ncontinue filtering down\n", append=True)
        if len(location_dictionary) == 1:
            window['-OUTPUT-'].update("jackpot\n", append=True)
            for key in location_dictionary.keys():
                window['-LOCATION_URI-'].update(key)
                window['-LOCATION_URI-'].update(readonly=True)
                window['-LOCATION_BARCODE-'].update(location_dictionary[key]['location_barcode'])
                window['-LOCATION_BARCODE-'].update(readonly=False)
                if location_dictionary[key]['location_barcode'] != "no value":
                    window['-LOCATION_BARCODE-'].update(readonly=True)
                window['-LOCATION_PROFILE-'].update(location_dictionary[key]['location_profile'])
                barcode_set = []
                window['-INVENTORY_OUTPUT-'].update("", append=False)
                for container in location_dictionary[key]['top_containers']:
                    window['-INVENTORY_OUTPUT-'].update(f"{container['containers_top_container_indicator']}: barcode {container['containers_top_container_barcode']}\n", append=True)
                    barcode_set.append(container['containers_top_container_indicator'])
                barcode_set = list(set(barcode_set))
                barcode_set.sort()
                window['-TOP_CONTAINERS-'].update(values=barcode_set, size=(15, 5))
    #to query spreadsheet by location barcode. Will yield all location info including top containers assigned to it
    if event == "Filter by Location Barcode":
        if values['-LOCATION_BARCODE-'] == "" or values['-LOCATION_BARCODE-'] == "no value":
            window['-OUTPUT-'].update("no barcode provided\nTry a different method or enter a valid barcode", append=True)
        else:
            new_inventory = inventory_data
            new_inventory = new_inventory[new_inventory['location_barcode'] == values['-LOCATION_BARCODE-']]
            new_data_set = dict_converter(new_inventory)
            location_dictionary = new_data_set[0]
            item_dictionary = new_data_set[1]
            item_barcode_dictionary = new_data_set[2]
            if len(location_dictionary) == 0:
                window['-OUTPUT-'].update("no matching barcode, check that it is entered correctly\n", append=True)
            if len(location_dictionary) > 1:
                window['-OUTPUT-'].update("more than one barcode match, manual system update is needed\n", append=True)
            if len(location_dictionary) == 1:
                window['-OUTPUT-'].update("jackpot\n", append=True)
                for key in location_dictionary.keys():
                    window['-LOCATION_URI-'].update(key, readonly=True)
                    window['-LOCATION_BARCODE-'].update(readonly=True)
                    barcode_set = []
                    window['-INVENTORY_OUTPUT-'].update("", append=False)
                    for container in location_dictionary[key]['top_containers']:
                        window['-INVENTORY_OUTPUT-'].update(f"{container['containers_top_container_indicator']}: barcode {container['containers_top_container_barcode']}\n", append=True)
                        barcode_set.append(container['containers_top_container_indicator'])
                    barcode_set = list(set(barcode_set))
                    barcode_set.sort()
                    window['-TOP_CONTAINERS-'].update(values=barcode_set, size=(15, 5))
    #to query the spreadsheet by barcode for a container. use for determining where a box goes
    if event == "Filter by Container Barcode":
        new_inventory = inventory_data
        new_inventory = new_inventory[new_inventory['containers_top_container_barcode'] == values['-TOP_CONTAINER_BARCODE-']]
        new_data_set = dict_converter(new_inventory)
        location_dictionary = new_data_set[0]
        item_dictionary = new_data_set[1]
        item_barcode_dictionary = new_data_set[2]
        for key in location_dictionary.keys():
            window['-LOCATION_URI-'].update(key, readonly=True)
            window['-LOCATION_BARCODE-'].update(location_dictionary[key]['location_barcode'], readonly=True)
            window['-INVENTORY_OUTPUT-'].update("", append=False)
            window['-INVENTORY_OUTPUT-'].update(f"Box {location_dictionary[key]['top_containers'][0]['containers_top_container_indicator']} should be located at {location_dictionary[key]['building']}, {location_dictionary[key]['floor']}, {location_dictionary[key]['room']}, {location_dictionary[key]['location_in_room']}\n", append=True)
            container_values = location_dictionary[key]['top_containers'][0]['containers_top_container_indicator']
            rss = location_dictionary[key]['location_in_room'].split(', ')
            window['-TOP_CONTAINERS-'].update(values=[container_values])
            if len(rss) > 1:
                window['-FLOOR-'].update(values=[location_dictionary[key]['floor']])
                window['-ROOM-'].update(values=[location_dictionary[key]['room']])
                window['-RANGE-'].update(values=[rss[0]])
                window['-SECTION-'].update(values=[rss[1]])
                window['-SHELF-'].update(values=[rss[2]])
    #to pull out the barcode information for a container as a specific location. operates as on-change from the drop-down menu
    if event == '-TOP_CONTAINERS-':
        top_container = values['-TOP_CONTAINERS-']
        new_data_set = dict_converter(new_inventory)
        location_dictionary = new_data_set[0]
        for container in location_dictionary[values['-LOCATION_URI-']]['top_containers']:
            if container['containers_top_container_indicator'] == top_container:
                window['-TOP_CONTAINER_BARCODE-'].update(container['containers_top_container_barcode'])
                if container['containers_top_container_barcode'] != "no value":
                    window['-TOP_CONTAINER_BARCODE-'].update(readonly=True)
                else:
                    window['-TOP_CONTAINER_BARCODE-'].update(readonly=False)
    #function to assign barcodes to a location while doing inventory work
    #first ensure the edit box is checked and you are logged into the system.
    #if that checks out get the most recent version of the location, add the barcode and push up the changes
    #write barcode for location back to file so you don't have to export a new copy every time
    if event == '-FIND_ME1-':
        if values['-LOCATIONS-'] != "":
            inventory_data = PD.read_csv(values['-LOCATIONS-'], dtype=object)
            inventory_data = inventory_data.drop_duplicates()
            inventory_data = inventory_data.fillna("no value")
            new_inventory = inventory_data
            an_inventory = new_inventory['containers_top_container_indicator'].str.startswith(values['-CONTAINER_SEARCH-'])
            new_inventory = new_inventory[an_inventory]
            new_inventory = new_inventory.sort_values(by=['location_in_room', 'floor'])
            window['-OUTPUT-'].update(f"{len(new_inventory)} rows\n", append=True)
            new_data_set = dict_converter(new_inventory)
            location_dictionary = new_data_set[0]
            item_dictionary = new_data_set[1]
            item_barcode_dictionary = new_data_set[2]
            print_string = ""
            for key in location_dictionary.keys():
                new_string = f"{location_dictionary[key]['room']}, {location_dictionary[key]['location_in_room']} ({location_dictionary[key]['location_profile']})\n"
                for container in location_dictionary[key]['top_containers']:
                    new_string = f"{new_string}\t{container['containers_top_container_indicator']}: {container['containers_container_profile']}\n"
                print_string = f"{print_string}{new_string}"
            print_string = f"{print_string}Copy into text editor to print out"
            SG.popup_scrolled(print_string, title="Container inventory", size=(100, 35), modal=True)
        else:
            window['-OUTPUT-'].update("please load a spreadsheet before trying this\n", append=True)
    if event == "-FIND_ME2-":
        if values['-LOCATIONS-'] != "":
            inventory_data = PD.read_csv(values['-LOCATIONS-'], dtype=object)
            inventory_data = inventory_data.drop_duplicates()
            inventory_data = inventory_data.fillna("no value")
            new_inventory = inventory_data
            an_inventory = new_inventory['containers_records_identifier'].str.startswith(values['-TX-'])
            new_inventory = new_inventory[an_inventory]
            new_inventory = new_inventory.sort_values(by=['location_in_room', 'floor'])
            window['-OUTPUT-'].update(f"{new_inventory[:5]}\n", append=True)
            new_data_set = dict_converter(new_inventory)
            location_dictionary = new_data_set[0]
            item_dictionary = new_data_set[1]
            item_barcode_dictionary = new_data_set[2]
            print_string = ""
            for key in location_dictionary.keys():
                new_string = f"{location_dictionary[key]['room']}, {location_dictionary[key]['location_in_room']} ({location_dictionary[key]['location_profile']})\n"
                for container in location_dictionary[key]['top_containers']:
                    new_string = f"{new_string}\t{container['containers_top_container_indicator']}: {container['containers_container_profile']}\n"
                print_string = f"{print_string}{new_string}"
            print_string = f"{print_string}Copy into text editor to print out"
            SG.popup_scrolled(print_string, title="TX# inventory", size=(100, 35), modal=True)
        else:
            window['-OUTPUT-'].update("please load a spreadsheet before trying this\n", append=True)
    if event == "Update location barcode":
        if values['-ENABLE_EDIT-'] is True:
            if values['-SESSION_TOKEN-'] != "":
                if len(location_dictionary) == 1:
                    keys = list(location_dictionary.keys())
                    if values['-LOCATION_BARCODE-'] != "no value" and values['-LOCATION_BARCODE-'] != "":
                        if values['-LOCATION_BARCODE-'] != location_dictionary[values['-LOCATION_URI-']]['location_barcode']:
                            the_url = f"{values['-API_URL-']}{keys[0]}"
                            headers = {'X-ArchivesSpace-Session': values['-SESSION_TOKEN-']}
                            something = requests.get(the_url, headers=headers).json()
                            something['barcode'] = values['-LOCATION_BARCODE-']
                            response = requests.post(the_url, json=something, headers=headers)
                            if response.status_code == 200:
                                window['-OUTPUT-'].update("update to location barcode successful\n", append=True)
                                try:
                                    inventory_data.loc[inventory_data['location_url'] == values['-LOCATION_URI-'], 'location_barcode'] = values['-LOCATION_BARCODE-']
                                    writer = inventory_data.to_csv(values['-LOCATIONS-'], index=False)
                                except:
                                    window['-OUTPUT-'].update("trouble updating spreadsheet, is it open? If so, update manually and close for further updates\n", append=True)
                        else:
                            window['-OUTPUT-'].update("trying to update barcode to same value, try again\n", append=False)
                    else:
                        window['-OUTPUT-'].update("will not update to null/no value barcodes\n", append=True)
                else:
                    window['-OUTPUT-'].update("need to narrow location single spot before proceeding\n", append=True)
            else:
                window['-OUTPUT-'].update("need to log into Aspace system to make updates\n", append=True)
        else:
            window['-OUTPUT-'].update("check enable edit to proceed\n", append=True)
    #function to assign a location profile for a shelf location while doing inventory work
    #first ensure the edit box is checked and you are logged into the system.
    #if that checks out get the most recent version of the location data, add or replace existing location profile info  and push up the changes
    #write location profile info for location back to file so you don't have to export a new copy every time
    if event == "Update location profile":
        if values['-ENABLE_EDIT-'] is True:
            if values['-SESSION_TOKEN-'] != "":
                if len(location_dictionary) == 1:
                    keys = list(location_dictionary.keys())
                    the_url = f"{values['-API_URL-']}{keys[0]}"
                    headers = {'X-ArchivesSpace-Session': values['-SESSION_TOKEN-']}
                    if values['-LOCATION_PROFILE_DROP-'] != "" and values['-LOCATION_PROFILE_DROP-'] != values['-LOCATION_PROFILE-']:
                        if values['-LOCATION_PROFILE_DROP-'] == "GemTrac":
                            location_profile = "/location_profiles/2"
                        elif values['-LOCATION_PROFILE_DROP-'] == "Narrow Width":
                            location_profile = "/location_profiles/3"
                        elif values['-LOCATION_PROFILE_DROP-'] == "Standard Width":
                            location_profile = "/location_profiles/1"
                        something = requests.get(the_url, headers=headers).json()
                        if "location_profile" in something.keys():
                            old_value = something['location_profile']['ref']
                            if old_value != location_profile:
                                something['location_profile']['ref'] = location_profile
                                my_response = requests.post(the_url, json=something, headers=headers)
                                if my_response.status_code == 200:
                                    window['-OUTPUT-'].update("location profile update successful\n", append=True)
                                    try:
                                        inventory_data.loc[inventory_data['location_url'] == values['-LOCATION_URI-'], 'location_profile'] = values['-LOCATION_PROFILE_DROP-']
                                        writer = inventory_data.to_csv(values['-LOCATIONS-'], index=False)
                                    except:
                                        window['-OUTPUT-'].update("trouble updating spreadsheet, is it open? If so, update manually and close for further updates\n", append=True)
                                else:
                                    window['-OUTPUT-'].update("location profile update failed\n", append=True)
                            else:
                                window['-OUTPUT-'].update(f"trying to update to same location profile, use something different\n", append=True)
                        else:
                            something['location_profile'] = {'ref': location_profile}
                            my_response = requests.post(the_url, json=something, headers=headers)
                            if my_response.status_code == 200:
                                window['-OUTPUT-'].update("location profile update successful\n", append=True)
                                try:
                                    inventory_data.loc[inventory_data['location_url'] == values['-LOCATION_URI-'], 'location_profile'] = values['-LOCATION_PROFILE_DROP-']
                                    writer = inventory_data.to_csv(values['-LOCATIONS-'], index=False)
                                except:
                                    window['-OUTPUT-'].update("trouble updating spreadsheet, is it open? If so, update manually and close for further updates\n", append=True)
                            else:
                                window['-OUTPUT-'].update("location profile update failed\n", append=True)
                    else:
                        window['-OUTPUT-'].update("need to select a proper location profile\n", append=True)
                else:
                    window['-OUTPUT-'].update("need to narrow the location to a single spot before proceeding\n", append=True)
            else:
                window['-OUTPUT-'].update("need to log into Aspace system to make updates\n", append=True)
        else:
            window['-OUTPUT-'].update(f"check enable edit to proceed\n", append=True)
    #function to assign barcodes to a box while doing inventory work
    #first ensure the edit box is checked and you are logged into the system.
    #if that checks out get the most recent version of the container, add the barcode and push up the changes
    #write barcode for container back to file so you don't have to export a new copy every time
    if event == "Update container barcode":
        if values['-ENABLE_EDIT-'] is True:
            if values['-SESSION_TOKEN-'] != "":
                headers = {"X-ArchivesSpace-Session": values['-SESSION_TOKEN-']}
                if values['-TOP_CONTAINER_BARCODE-'] != "no value" and values['-TOP_CONTAINER_BARCODE-'] != "":
                    container_set = requests.get(f"{values['-API_URL-']}/repositories/2/find_by_id/top_containers", headers=headers, params={"indicator[]": values['-TOP_CONTAINERS-']}).json()
                    if len(container_set['top_containers']) == 1:
                        my_container = container_set['top_containers'][0]
                        my_container_json = requests.get(f"{values['-API_URL-']}{my_container['ref']}", headers=headers).json()
                        my_container_json['barcode'] = values['-TOP_CONTAINER_BARCODE-']
                        response = requests.post(f"{values['-API_URL-']}{my_container['ref']}", headers=headers, json=my_container_json)
                        if response.status_code == 200:
                            window['-OUTPUT-'].update("updated container barcode succesfully\n", append=True)
                            try:
                                inventory_data.loc[inventory_data['containers_top_container_indicator'] == values['-TOP_CONTAINERS-'], 'containers_top_container_barcode'] = values['-TOP_CONTAINER_BARCODE-']
                                writer = inventory_data.to_csv(values['-LOCATIONS-'], index=False)
                            except:
                                window['-OUTPUT-'].update("trouble updating spreadsheet, is it open? If so, update manually and close for further updates\n", append=True)
                        else:
                            window['-OUTPUT-'].update("problem updating top container barcode, you should look into that\n", append=True)
                    else:
                        window['-OUTPUT-'].update("looks like more than one top container has that name, review and try again\n", append=True)
                else:
                    window['-OUTPUT-'].update("will not update to null/no value barcodes\n", append=True)
            else:
                window['-OUTPUT-'].update("need to log into Aspace system to make update\n", append=True)
        else:
            window['-OUTPUT-'].update("check enable edit to proceed\n", append=True)
    if event == "-barcode_shelves_shelf_filter-":
        new_inventory = inventory_data
        my_floor = values['-FLOOR3-']
        my_room = values['-ROOM3-']
        if values['-FLOOR3-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR3-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM3-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM3-'])
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        window['-FLOOR3-'].update(value=my_floor, size=(25, 5))
        window['-ROOM3-'].update(value=my_room, size=(25, 5))
    if event == "-barcode_shelves_shelf_generate-":
        aggregated = f"{values['-RANGE3-']}, {values['-SECTION3-']}, {values['-SHELF3-']}"
        new_inventory = inventory_data
        if values['-FLOOR3-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR3-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM3-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM3-'])
            new_inventory = new_inventory[an_inventory]
        while aggregated.endswith(",") or aggregated.endswith(" "):
            aggregated = aggregated[:-1]
        an_inventory = new_inventory['location_in_room'].str.contains(aggregated)
        new_inventory = new_inventory[an_inventory]
        listy = new_inventory.columns
        for row in new_inventory.itertuples():
            pictionary = row_converter(row, listy)
            short_dirpath = pictionary['location_in_room'].split(", ")
            short_dirpath = f"{values['-ROOM3-']}/{short_dirpath[0]}, {short_dirpath[1]}"
            my_barcode = pictionary['location_barcode'].replace(",","-")
            output_filepath = os.path.join(values['-barcode_graphic_folder-'], short_dirpath, my_barcode.replace("/", ""))
            create_directory(output_filepath)
            my_barcode = my_barcodec(my_barcode, writer=ImageWriter(), add_checksum=False)
            full_barcode = my_barcode.save(output_filepath, options={"module_width": float(values['-image_width-'])})
            window['-OUTPUT-'].update(f"{output_filepath} generated\n", append=True)
        SG.popup(f"Generated barcode, stored at:\n\t{short_dirpath}\nunder parent directory {values['-barcode_graphic_folder-']}", title="Barcode popup", modal=True)
    if event == "-barcode_shelves_section_filter-":
        new_inventory = inventory_data
        my_floor = values['-FLOOR4-']
        my_room = values['-ROOM4-']
        print(f"{my_floor}, {my_room}")
        if values['-FLOOR4-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR4-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM4-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM4-'])
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        window['-FLOOR4-'].update(value=my_floor, size=(25, 5))
        window['-ROOM4-'].update(value=my_room, size=(25, 5))
    if event == "-barcode_shelves_section_generate-":
        aggregated = f"{values['-RANGE4-']}, {values['-SECTION4-']}"
        new_inventory = inventory_data
        if values['-FLOOR4-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR4-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM4-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM4-'])
            new_inventory = new_inventory[an_inventory]
        while aggregated.endswith(",") or aggregated.endswith(" "):
            aggregated = aggregated[:-1]
        an_inventory = new_inventory['location_in_room'].str.contains(aggregated)
        new_inventory = new_inventory[an_inventory]
        listy = new_inventory.columns
        list_of_shelves = set()
        for row in new_inventory.itertuples():
            pictionary = row_converter(row, listy)
            short_dirpath = pictionary['location_in_room'].split(", ")
            short_dirpath = f"{values['-ROOM4-']}/{short_dirpath[0]}, {short_dirpath[1]}"
            my_barcode = pictionary['location_barcode'].replace(", ","-")
            output_filepath = os.path.join(values['-barcode_graphic_folder-'], short_dirpath,
                                           my_barcode.replace("/", ""))
            create_directory(output_filepath)
            my_barcode = my_barcodec(my_barcode, writer=ImageWriter(), add_checksum=False)
            full_barcode = my_barcode.save(output_filepath, options={"module_width": float(values['-image_width-'])})
            window['-OUTPUT-'].update(f"{output_filepath} generated\n", append=True)
            list_of_shelves.add(short_dirpath)
        list_of_shelves = list(list_of_shelves)
        list_of_shelves.sort()
        list_of_shelves_text = ""
        for item in list_of_shelves:
            list_of_shelves_text += f"\n\t{item}"
        SG.popup(f"Generated barcode, stored at:{list_of_shelves_text}\nunder parent directory {values['-barcode_graphic_folder-']}", title="Barcode popup", modal=True)
    if event == "-barcode_shelves_range_filter-":
        new_inventory = inventory_data
        my_floor = values['-FLOOR5-']
        my_room = values['-ROOM5-']
        if values['-FLOOR5-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR5-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM5-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM5-'])
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        window['-FLOOR5-'].update(value=my_floor, size=(25, 5))
        window['-ROOM5-'].update(value=my_room, size=(25, 5))
    if event == "-barcode_shelves_range_generate-":
        aggregated = f"{values['-RANGE5-']}, {values['-SECTION5-']}, {values['-SHELF5-']}"
        aggregated2 = f"{values['-RANGE6-']}, {values['-SECTION6-']}, {values['-SHELF6-']}"
        my_floor = values['-FLOOR5-']
        my_room = values['-FLOOR5-']
        if values['-FLOOR5-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR5-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM5-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM5-'])
            new_inventory = new_inventory[an_inventory]
        list_of_lists = [aggregated, aggregated2]
        current = aggregated
        try:
            range = int(values['-RANGE5-'].split(" ")[-1])
            end_range = int(values['-RANGE6-'].split(" ")[-1])
        except ValueError as e:
            SG.popup_error_with_traceback(
                "Could not convert location coordinates into something processable. Try outputting by section instead.",
                e)
            raise
        if "Range" not in values['-RANGE5-'] or "Range" not in values['-RANGE6-'] or "Section" not in values[
            '-SECTION5-'] or "Section" not in values['-SECTION6-'] or "Shelf" not in values[
            '-SHELF5-'] or "Shelf" not in values['-SHELF6-']:
            window['-OUTPUT-'].update(
                "This functionality is meant ONLY for numeric Range/Section/Shelf. Try outputting by section instead.")
        else:
            if values['-SECTION5-'] != "":
                section = int(values['-SECTION5-'].split(" ")[-1])
            else:
                section = 0
            if values['-SHELF5-'] != "":
                shelf = int(values['-SHELF5-'].split(" ")[-1])
            else:
                shelf = 0
            if values['-SECTION6-'] != "":
                end_section = int(values['-SECTION6-'].split(" ")[-1])
            else:
                end_section = 30
            if values['-SHELF6-'] != "":
                end_shelf = int(values['-SHELF6-'].split(" ")[-1])
            else:
                end_shelf = 20
            while current != aggregated2:
                new_current = ""
                window['-OUTPUT-'].update(f"{current}\n", append=True)
                if range == end_range:
                    new_range = str(range)
                    while len(new_range) < 2:
                        new_range = f"0{new_range}"
                    window['-OUTPUT-'].update("Range match\n", append=True)
                    if section == end_section:
                        new_section = str(section)
                        while len(new_section) < 2:
                            new_section = f"0{new_section}"
                        window['-OUTPUT-'].update("Section match\n", append=True)
                        if shelf != end_shelf:
                            shelf += 1
                            new_shelf = str(shelf)
                            while len(new_shelf) < 2:
                                new_shelf = f"0{new_shelf}"
                            new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                            list_of_lists.append(new_current)
                            current = new_current
                            new_current = ""
                    if section != end_section:
                        if shelf == 20:
                            section += 1
                            shelf = 0
                        if section == 30:
                            range += 1
                        shelf += 1
                        new_range = str(range)
                        while len(new_range) < 2:
                            new_range = f"0{new_range}"
                        new_section = str(section)
                        while len(new_section) < 2:
                            new_section = f"0{new_section}"
                        new_shelf = str(shelf)
                        while len(new_shelf) < 2:
                            new_shelf = f"0{new_shelf}"
                        new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                        list_of_lists.append(new_current)
                        current = new_current
                        new_current = ""
                if range != end_range:
                    if shelf == 20:
                        section += 1
                        shelf = 0
                    if section == 30:
                        range += 1
                        section = 0
                    shelf += 1
                    new_range = str(range)
                    while len(new_range) < 2:
                        new_range = f"0{new_range}"
                    new_section = str(section)
                    while len(new_section) < 2:
                        new_section = f"0{new_section}"
                    new_shelf = str(shelf)
                    while len(new_shelf) < 2:
                        new_shelf = f"0{new_shelf}"
                    new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                    list_of_lists.append(new_current)
                    current = new_current
                    new_current = ""
        list_of_lists = list(set(list_of_lists))
        listy = new_inventory.columns
        list_of_shelves = set()
        for row in new_inventory.itertuples():
            pictionary = row_converter(row, listy)
            if pictionary['location_in_room'] in list_of_lists:
                short_filepath = f"{pictionary['room']}/{pictionary['location_in_room'].split(', ')[0]}, {pictionary['location_in_room'].split(', ')[1]}"
                my_barcode = pictionary['location_barcode'].replace(",","-")
                window['-OUTPUT-'].update(f"Outputting {my_barcode}\n", append=True)
                output_filepath = os.path.join(values['-barcode_graphic_folder-'], short_filepath, my_barcode.replace("/", ""))
                create_directory(output_filepath)
                my_barcode = my_barcodec(my_barcode, writer=ImageWriter(), add_checksum=False)
                full_barcode = my_barcode.save(output_filepath, options={'module_width': float(values['-image_width-'])})
                list_of_shelves.add(short_filepath)
        list_of_shelves = list(list_of_shelves)
        list_of_shelves.sort()
        list_of_shelves_text = ""
        for item in list_of_shelves:
            list_of_shelves_text += f"\n\t{item}"
        SG.popup(f"Generated barcodes, stored at:{list_of_shelves_text}\nunder parent directory {values['-barcode_graphic_folder-']}", title="Barcode popup", modal=True)
    if event == "-barcode_containers_shelf_filter-":
        new_inventory = inventory_data
        my_floor = values['-FLOOR7-']
        my_room = values['-ROOM7-']
        if values['-FLOOR7-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR7-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM7-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM7-'])
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        window['-FLOOR7-'].update(value=my_floor, size=(25,5))
        window['-ROOM7-'].update(value=my_room, size=(25,5))
    if event == "-barcode_container_shelf_generate-":
        aggregated = f"{values['-RANGE7-']}, {values['-SECTION7-']}, {values['-SHELF7-']}"
        new_inventory = inventory_data
        if values['-FLOOR7-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR7-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM7-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM7-'])
            new_inventory = new_inventory[an_inventory]
        while aggregated.endswith(",") or aggregated.endswith(" "):
            aggregated = aggregated[:-1]
        an_inventory = new_inventory['location_in_room'].str.contains(aggregated)
        new_inventory = new_inventory[an_inventory]
        short_filepath = f"{values['-ROOM7-']}/{aggregated}"
        item_dictionary = dict_converter(new_inventory)[1]
        for key in item_dictionary.keys():
            my_barcode = item_dictionary[key]['containers_top_container_barcode']
            output_filepath = os.path.join(values['-barcode_graphic_folder-'], short_filepath, my_barcode.replace("/", ""))
            create_directory(output_filepath)
            my_barcode = my_barcodec(my_barcode, writer=ImageWriter(), add_checksum=False)
            full_barcode = my_barcode.save(output_filepath, options={"module_width": float(values['-image_width-'])})
            window['-OUTPUT-'].update(f"{output_filepath} generated\n", append=True)
        SG.popup(f"Generated barcodes, stored at:\n\t{short_filepath}\nunder parent directory {values['-barcode_graphic_folder-']}", title="Barcode popup", modal=True)
    if event == "-barcode_containers_range_filter-":
        new_inventory = inventory_data
        my_floor = values['-FLOOR8-']
        my_room = values['-ROOM8-']
        if values['-FLOOR8-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR8-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM8-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM8-'])
            new_inventory = new_inventory[an_inventory]
        new_data_set = dict_converter(new_inventory)
        window['-FLOOR8-'].update(value=my_floor, size=(25,5))
        window['-ROOM8-'].update(value=my_room, size=(25,5))
    if event == "-barcode_containers_range_generate-":
        aggregated = f"{values['-RANGE8-']}, {values['-SECTION8-']}, {values['-SHELF8-']}"
        aggregated2 = f"{values['-RANGE9-']}, {values['-SECTION9-']}, {values['-SHELF9-']}"
        my_floor = values['-FLOOR8-']
        my_room = values['-FLOOR8-']
        if values['-FLOOR8-'] != "":
            an_inventory = new_inventory['floor'].str.contains(values['-FLOOR8-'])
            new_inventory = new_inventory[an_inventory]
        if values['-ROOM8-'] != "":
            an_inventory = new_inventory['room'].str.contains(values['-ROOM8-'])
            new_inventory = new_inventory[an_inventory]
        list_of_lists = [aggregated, aggregated2]
        current = aggregated
        try:
            range = int(values['-RANGE8-'].split(" ")[-1])
            end_range = int(values['-RANGE9-'].split(" ")[-1])
        except ValueError as e:
            SG.popup_error_with_traceback(
                "Could not convert location coordinates into something processable. Try outputting by section instead.",
                e)
            raise
        if "Range" not in values['-RANGE8-'] or "Range" not in values['-RANGE9-'] or "Section" not in values[
            '-SECTION8-'] or "Section" not in values['-SECTION9-'] or "Shelf" not in values[
            '-SHELF8-'] or "Shelf" not in values['-SHELF9-']:
            window['-OUTPUT-'].update(
                "This functionality is meant ONLY for numeric Range/Section/Shelf, for other types of shelving use the checkboxes below or use 'Whole room'")
        else:
            if values['-SECTION8-'] != "":
                section = int(values['-SECTION8-'].split(" ")[-1])
            else:
                section = 0
            if values['-SHELF8-'] != "":
                shelf = int(values['-SHELF8-'].split(" ")[-1])
            else:
                shelf = 0
            if values['-SECTION9-'] != "":
                end_section = int(values['-SECTION9-'].split(" ")[-1])
            else:
                end_section = 30
            if values['-SHELF9-'] != "":
                end_shelf = int(values['-SHELF9-'].split(" ")[-1])
            else:
                end_shelf = 20
            while current != aggregated2:
                new_current = ""
                window['-OUTPUT-'].update(f"{current}\n", append=True)
                if range == end_range:
                    new_range = str(range)
                    while len(new_range) < 2:
                        new_range = f"0{new_range}"
                    window['-OUTPUT-'].update("Range match\n", append=True)
                    if section == end_section:
                        new_section = str(section)
                        while len(new_section) < 2:
                            new_section = f"0{new_section}"
                        window['-OUTPUT-'].update("Section match\n", append=True)
                        if shelf != end_shelf:
                            shelf += 1
                            new_shelf = str(shelf)
                            while len(new_shelf) < 2:
                                new_shelf = f"0{new_shelf}"
                            new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                            list_of_lists.append(new_current)
                            current = new_current
                            new_current = ""
                    if section != end_section:
                        if shelf == 20:
                            section += 1
                            shelf = 0
                        if section == 30:
                            range += 1
                        shelf += 1
                        new_range = str(range)
                        while len(new_range) < 2:
                            new_range = f"0{new_range}"
                        new_section = str(section)
                        while len(new_section) < 2:
                            new_section = f"0{new_section}"
                        new_shelf = str(shelf)
                        while len(new_shelf) < 2:
                            new_shelf = f"0{new_shelf}"
                        new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                        list_of_lists.append(new_current)
                        current = new_current
                        new_current = ""
                if range != end_range:
                    if shelf == 20:
                        section += 1
                        shelf = 0
                    if section == 30:
                        range += 1
                        section = 0
                    shelf += 1
                    new_range = str(range)
                    while len(new_range) < 2:
                        new_range = f"0{new_range}"
                    new_section = str(section)
                    while len(new_section) < 2:
                        new_section = f"0{new_section}"
                    new_shelf = str(shelf)
                    while len(new_shelf) < 2:
                        new_shelf = f"0{new_shelf}"
                    new_current = f"Range {new_range}, Section {new_section}, Shelf {new_shelf}"
                    list_of_lists.append(new_current)
                    current = new_current
                    new_current = ""
        list_of_lists = list(set(list_of_lists))
        listy = new_inventory.columns
        list_of_shelves = set()
        for row in new_inventory.itertuples():
            pictionary = row_converter(row, listy)
            if pictionary['location_in_room'] in list_of_lists:
                short_filepath = f"{pictionary['room']}/{pictionary['location_in_room']}"
                my_barcode = pictionary['containers_top_container_barcode']
                window['-OUTPUT-'].update(f"Outputting {my_barcode}\n", append=True)
                output_filepath = os.path.join(values['-barcode_graphic_folder-'], short_filepath, my_barcode.replace("/", ""))
                create_directory(output_filepath)
                my_barcode = my_barcodec(my_barcode, writer=ImageWriter(), add_checksum=False)
                full_barcode = my_barcode.save(output_filepath, options={'module_width': float(values['-image_width-'])})
                list_of_shelves.add(short_filepath)
        list_of_shelves = list(list_of_shelves)
        list_of_shelves.sort()
        list_of_shelves_text = ""
        for item in list_of_shelves:
            list_of_shelves_text += f"\n\t{item}"
        SG.popup(f"Generated barcodes, stored at:{list_of_shelves_text}\nunder parent directory {values['-barcode_graphic_folder-']}", title="Barcode popup", modal=True)
    if event == "-container_txNumber_pull-":
        new_df = PD.read_csv(values['-LOCATIONS-'], dtype=object)
        new_df = new_df[new_df['containers_records_identifier'] == values['-container_range_identifier-']]
        new_df_list = ["containers_top_container_indicator", "containers_top_container_barcode"]
        new_df_columns = new_df.columns
        for item in new_df_columns:
            if item not in new_df_list:
                new_df = new_df.drop(columns=[item])
        window['-container_table-'].update(values=new_df.values.tolist())
    if event == '-barcode_containers_txNumber_generate-':
        new_df = PD.read_csv(values['-LOCATIONS-'], dtype=object)
        new_df = new_df[new_df['containers_records_identifier'] == values['-container_range_identifier-']]
        new_df_list = ["containers_top_container_indicator", "containers_top_container_barcode"]
        if values['-container_table_printall-'] is False:
            container_list = []
            newer_df = new_df.values.tolist()
            for row in values['-container_table-']:
                my_barcode = new_df.iloc[row]["containers_top_container_barcode"]
                output_filepath = os.path.join(values['-barcode_graphic_folder-'], my_barcode.replace("/", ""))
                create_directory(output_filepath)
                window['-OUTPUT-'].update(f"{my_barcode}\n", append=True)
                my_barcode = my_barcodec(my_barcode, writer=ImageWriter(), add_checksum=False)
                full_barcode = my_barcode.save(output_filepath, options={"module_width": float(values['-image_width-'])})
        if values['-container_table_printall-'] is True:
            listy = new_df.columns
            for row in new_df.itertuples():
                pictionary = row_converter(row, listy)
                my_barcode = pictionary["containers_top_container_barcode"]
                output_filepath = os.path.join(values['-barcode_graphic_folder-'], my_barcode.replace("/", ""))
                create_directory(output_filepath)
                window['-OUTPUT-'].update(f"{my_barcode}\n", append=True)
                my_barcode = my_barcodec(my_barcode, writer=ImageWriter(), add_checksum=False)
                full_barcode = my_barcode.save(output_filepath, options={'module_width': float(values['-image_width-'])})
            print("done printing")
        SG.popup(f"Generated selected barcodes stored at {values['-barcode_graphic_folder-']}", title="Barcode popup", modal=True)
    if event == "-barcode_manual_generate-":
        output_filepath = os.path.join(values['-barcode_graphic_folder-'], values['-barcode_manual-'].replace("/" ,""))
        create_directory(output_filepath)
        window['-OUTPUT-'].update(values['-barcode_manual-']+"\n", append=True)
        my_barcode = my_barcodec(values['-barcode_manual-'], writer=ImageWriter(), add_checksum=False)
        full_barcode = my_barcode.save(output_filepath, options={'module_width': float(values['-image_width-'])})
    if event == "Close" or event == SG.WIN_CLOSED:
        break
window.close()


