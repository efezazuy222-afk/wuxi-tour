#!/usr/bin/env python3
import os, random, subprocess
from datetime import datetime

PROJECT = "/mnt/c/projects/nanjing-tour"
TOURS = PROJECT + "/src/content/tours"
BLOGS = PROJECT + "/src/content/blog"

TOUR_TPL = {
    "历史古迹": [
        ("南京六朝博物馆之旅", "走进六朝博物馆。", "南京长江路", 128, "半日游", 4.8, 67),
        ("南京阅江楼之旅", "登临阅江楼远眺长江。", "南京下关区", 88, "半日游", 4.7, 45),
    ],
    "文化体验": [
        ("南京云锦博物馆之旅", "了解千年织锦技艺。", "南京建邺区", 98, "半日游", 4.8, 52),
        ("南京老门东之旅", "漫步老门东品味市井生活。", "南京秦淮区", 68, "半日游", 4.9, 134),
    ],
}

BLOG_TPL = {
    "旅行攻略": [
        ("南京亲子游攻略", "南京亲子游最佳玩法！", "亲子攻略", 6),
        ("南京拍照打卡地推荐", "南京10个超出片打卡地。", "拍照打卡", 5),
    ],
    "美食探店": [
        ("南京老字号美食地图", "本地人私藏老字号美食。", "美食探店", 7),
    ],
}

def gen_tour():
    cat = random.choice(list(TOUR_TPL.keys()))
    name, desc, loc, price, dur, rating, reviews = random.choice(TOUR_TPL[cat])
    slug = "auto-" + datetime.now().strftime("%Y%m%d%H%M%S")
    txt = '---\ntitle: "' + name + '"\ncategory: "' + cat + '"\ndescription: "' + desc + '"\ncover: "/img/hero.jpg"\ngallery:'
    txt += '\n  - "/img/hero.jpg"\n  - "/img/hero.jpg"\n  - "/img/hero.jpg"\n  - "/img/hero.jpg"'
    txt += '\nduration: "' + dur + '"\nlocation: "' + loc + '"\nprice: ' + str(price)
    txt += '\npricing:\n  - {label: "基础套餐", price: ' + str(price) + ', multiplier: 1}'
    txt += '\n  - {label: "舒适套餐", price: ' + str(int(price*1.4)) + ', multiplier: 1.4}'
    txt += '\n  - {label: "豪华套餐", price: ' + str(int(price*2)) + ', multiplier: 2}'
    txt += '\nrating: ' + str(rating) + '\nreviews: ' + str(reviews)
    txt += '\nfacilities:\n  - 专业导游\n  - 景区门票\n  - 旅游意外险\n  - 矿泉水\n---\n\n'
    txt += '**' + name + '** ' + desc + '\n\n咨询热线：400-858-0518\n'
    with open(TOURS + "/" + slug + ".mdx", "w", encoding="utf-8") as f:
        f.write(txt)
    return name

def gen_blog():
    cat = random.choice(list(BLOG_TPL.keys()))
    title, desc, cate, read = random.choice(BLOG_TPL[cat])
    slug = "auto-" + datetime.now().strftime("%Y%m%d%H%M%S")
    date = datetime.now().strftime("%Y-%m-%d")
    txt = '---\ntitle: "' + title + '"\ncover: "/img/hero.jpg"'
    txt += '\ndate: "' + date + '"\ncategory: "' + cate + '"\ndescription: "' + desc + '"'
    txt += '\ntags: [南京旅游, ' + cate + ']\nreadTime: ' + str(read)
    txt += '\nauthor: {name: "澜青旅行顾问", job: "南京旅游规划师", avatar: "/img/avatar-none.jpg"}\n---\n\n'
    txt += '# ' + title + '\n\n' + desc + '\n\n咨询热线：400-858-0518\n'
    with open(BLOGS + "/" + slug + ".mdx", "w", encoding="utf-8") as f:
        f.write(txt)
    return title

def deploy():
    import subprocess
    PROJECT = "/mnt/c/projects/nanjing-tour"
    subprocess.run("cd " + PROJECT + " && npm run build 2>&1 | tail -3", shell=True, timeout=180)
    subprocess.run("cd " + PROJECT + " && git add -A && git commit --allow-empty -m 'auto publish' && git push origin main --force 2>&1", shell=True, timeout=120)
    return "ok"

def main():
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    if random.random() < 0.5:
        r = gen_tour()
        print("[" + now + "] 路线: " + r)
    else:
        r = gen_blog()
        print("[" + now + "] 攻略: " + r)
    # d = deploy()
    print("[" + now + "] " + d)

if __name__ == "__main__":
    main()
