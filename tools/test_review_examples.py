"""复算《第 1–15 集复查表》的读数。仅用标准库，沿用各集写明的舍入常数。"""
from math import erf, exp, log, pi, sqrt
import unittest

R = 8.314  # J/(mol K)
K = 1.38e-23  # J/K，片中近似值


class Examples(unittest.TestCase):
    def test_01_sealed_vessel(self):
        # 两次均为 298 K，水蒸气都饱和，气相体积相等。
        self.assertAlmostEqual(.352 + 1.216, 1.100 + .468)
        self.assertAlmostEqual((25-38)*.001*R*298/10, -3.22, places=2)  # kPa
        self.assertEqual([p*v*.001 for p, v in [(100, 20), (200, 10)]], [2, 2])

    def test_02_five_minutes(self):
        capacity = (880-860)*.1  # g
        dissolved = [capacity*(1-exp(-k*5)) for k in [.2, .4]]
        self.assertEqual([round(m, 2) for m in dissolved], [1.26, 1.73])
        self.assertEqual([round(3-m, 2) for m in dissolved], [1.74, 1.27])
        self.assertEqual(3-capacity, 1)

    def test_03_cooling(self):
        ratios = [(62-20)/60, (56-20)/60]
        self.assertEqual([round(20+60*ratios[i]*ratios[j], 1)
                          for i, j in [(0, 0), (1, 1), (0, 1)]], [49.4, 41.6, 45.2])

    def test_04_cup(self):
        teq = [(840*70+60*t)/(840+60) for t in [25, 55, 70, 85]]
        self.assertEqual(teq, [67, 69, 70, 71])
        self.assertEqual((70-teq[0])*840, (teq[0]-25)*60)

    def test_05_gauge(self):
        after = [(p+100)*1.1-100 for p in [100, 80]]
        self.assertEqual([round(p) for p in after], [120, 98])
        self.assertAlmostEqual((after[1]/80-1)*100, 22.5)

    def test_06_intercept(self):
        # 练习数据的直线截距，不能代替普适气体常数。
        intercepts = [8.31 + (8.31-y)*20/(p-20) for p, y in [(40, 8.30), (80, 8.20)]]
        self.assertEqual([round(i, 3) for i in intercepts], [8.320, 8.347])

    def test_07_thumb(self):
        def force(pv, volume):
            return (pv/volume-100)*1000*2e-4

        self.assertEqual([force(pv, 10) for pv in (2000, 1500)], [20, 10])
        self.assertEqual([round(force(pv, 9)-force(pv, 10), 2)
                          for pv in (2000, 1500)], [4.44, 3.33])

    def test_08_maxwell(self):
        nitrogen, helium = (sqrt(2*K*300/m) for m in (4.65e-26, 6.64e-27))
        self.assertEqual([round(nitrogen), round(helium)], [422, 1117])

        def cdf(v):
            x = v/nitrogen
            return erf(x)-2*x/sqrt(pi)*exp(-x*x)

        self.assertEqual(round(100*(cdf(450)-cdf(400)), 1), 9.8)

    def test_09_bin_width_and_modes(self):
        m = 4.65e-26
        widths = [.5*m*((v+5)**2-(v-5)**2)*1e21 for v in [300, 600]]
        self.assertEqual([round(w, 4) for w in widths], [.1395, .2790])
        self.assertEqual([round(K*300*c*1e21, 2) for c in [.5, 1]], [2.07, 4.14])
        self.assertEqual(round(sqrt(2*K*600/m)), 597)

    def test_10_scale_height(self):
        h = R*293/(.029*9.81)
        self.assertEqual(round(h), 8563)
        self.assertAlmostEqual(h*log(101.30/100.95), 29.6, places=1)
        self.assertAlmostEqual(h*log(100.95/100.90), 4.2, places=1)

    def test_11_hard_spheres(self):
        path = 1/(sqrt(2)*pi*(.37e-9)**2*2.5e25)
        self.assertAlmostEqual(path*1e9, 65.76, places=2)
        self.assertEqual(round(450/path/1e8), 68)
        self.assertEqual(round(2*path*1e9), 132)

    def test_12_two_baselines(self):
        volumes = [1e-3, .5e-3, .1e-3]  # m³/mol
        p = [(R*300/(v-3.87e-5)-.137/v**2)/1e6 for v in volumes]
        ideal = [R*300/v/1e6 for v in volumes]
        self.assertEqual([round(x, 3) for x in (p[0], p[1], ideal[1])], [2.458, 4.859, 4.988])
        self.assertLess(p[1], 2*p[0])
        self.assertGreater(p[2], ideal[2])
        self.assertEqual([round(x, 2) for x in (p[2], ideal[2])], [26.99, 24.94])

    def test_13_plateau_and_units(self):
        # 同一温度分别算模型端点与 NIST 氮气 Antoine 关联式。
        for v in (66.52e-6, 320.53e-6):
            self.assertAlmostEqual((R*110/(v-3.87e-5)-.137/v**2)/1e6, 1.91, places=2)
        self.assertAlmostEqual(10**(3.7362-264.651/(110-6.788))/10, 1.49, places=2)
        self.assertAlmostEqual(27.95/1.01325, 27.6, places=1)  # R32，45 ℃，bar 转 atm

    def test_14_two_cylinders(self):
        def amount(bar, z):
            return bar*1e5*.010/(z*R*300)

        a, b = amount(100, .98), amount(200, 1.04)
        self.assertEqual([round(v, 1) for v in (a, b, 2*a, 2*a-b)], [40.9, 77.1, 81.8, 4.7])
        self.assertAlmostEqual(b/a, 2*.98/1.04)
        self.assertAlmostEqual(amount(200, .98)/a, 2)

    def test_15_pair_only(self):
        def force(r):
            q = (.3/r)**6
            return 24/r*(2*q*q-q)  # ε = 1 zJ，距离用 nm，力用 pN

        r0 = .3*2**(1/6)
        self.assertAlmostEqual(force(r0), 0)
        self.assertAlmostEqual(r0, .337, places=3)
        self.assertGreater(force(.3), 0)
        self.assertAlmostEqual(force(.6), -.60547, places=5)
        self.assertAlmostEqual(force(1.2), -.00488, places=5)
        self.assertAlmostEqual(100*force(1.2)/force(.6), .806, places=3)


if __name__ == "__main__":
    unittest.main()
