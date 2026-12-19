import json, random
random.seed(20261220)
sources=["تجميعات ديسمبر 2026","إيهاب لفظي","المعاصر عماد كمي","المفكر","فهد البابطين","أينشتاين", "دال", "مجتهد", "تفوق", "المنصف", "ناصر عبدالكريم", "جدير", "أبعاد", "فارس القدرات", "إيهاب", "عماد"]
verbal=[
("تناظر لفظي","كتاب : قراءة","قلم : كتابة",["ماء : عطش","باب : منزل","شمس : ليل"],"العلاقة وسيلة وغايتها"),
("تناظر لفظي","طبيب : مستشفى","معلم : مدرسة",["سائق : طريق","خباز : قمح","رسام : لون"],"شخص ومكان عمله"),
("مفردات","معنى كلمة: جليّ","واضح",["غامض","بعيد","ثقيل"],"جلي يعني واضح"),
("مفردات","معنى كلمة: أذعن","خضع واستسلم",["رفض","هرب","نسي"],"أذعن أي خضع"),
("إكمال جمل","العلم ..... يرفع صاحبه إذا اقترن بالعمل","النافع",["المهمل","البعيد","الخفي"],"العلم النافع"),
("إكمال جمل","من جدّ ..... ومن زرع حصد","وجد",["نام","تعب","سافر"],"مثل معروف"),
("تناظر لفظي","نحلة : عسل","بقرة : حليب",["أسد : غابة","طائر : سماء","سمكة : ماء"],"منتج ومنتجه"),
("مفردات","ضد كلمة: سخيّ","بخيل",["كريم","شجاع","صبور"],"ضد السخي البخيل"),
("إكمال جمل","لا تؤجل عمل اليوم إلى ..... ","الغد",["الأمس","الظهر","المساء"],"إدارة الوقت"),
("تناظر لفظي","مفتاح : قفل","كلمة سر : حساب",["باب : جدار","نافذة : هواء","سقف : منزل"],"وسيلة فتح"),
]
def quant(i):
 a=6+i*3; b=4+i
 kind=i%5
 if kind==0:
  ans=a*b; return ("حساب","ما ناتج " + str(a) + " × " + str(b) + "؟",str(ans),[str(ans+a),str(ans-b),str(ans+10)],"اضرب العددين مباشرة")
 if kind==1:
  ans=a+b*2; return ("جبر","إذا كان س = " + str(b) + " فما قيمة " + str(a) + " + 2س؟",str(ans),[str(ans+2),str(ans-3),str(a*b)],"عوّض قيمة س")
 if kind==2:
  ans=a*5; return ("نسبة مئوية","ما 25٪ من " + str(a*20) + "؟",str(ans),[str(ans+5),str(ans-5),str(a*10)],"ربع العدد")
 if kind==3:
  ans=(a+4)*2; return ("هندسة","محيط مستطيل طوله " + str(a) + " وعرضه 4 يساوي؟",str(ans),[str(ans+4),str(a*4),str(ans-2)],"المحيط = 2(الطول+العرض)")
 ans=a+b; return ("متتابعات","أكمل: " + str(a) + "، " + str(a+b) + "، " + str(a+2*b) + "، ...",str(a+3*b),[str(a+2*b+1),str(a+4*b),str(ans)],"الفرق ثابت")
questions=[]
for si,source in enumerate(sources):
 for i in range(20):
  if source=="إيهاب لفظي" or (source in ("فهد البابطين","المفكر") and i%2==0):
   skill,text,correct,wrongs,exp=verbal[(i+si)%len(verbal)]
   text=text+" ("+source+" " + str(i+1) + ")"
  else:
   skill,text,correct,wrongs,exp=quant(i+si*7)
  opts=wrongs+[correct]; random.shuffle(opts)
  questions.append({"id":"cloud-"+str(si)+"-"+str(i),"bank":source,"skill":skill,"text":text,"options":opts,"answer":opts.index(correct),"explanation":exp,"hint":"فكّر خطوة خطوة"})
payload={"version":1,"updatedAt":"2026-12-20","questions":questions}
open("banks.json","w",encoding="utf-8").write(json.dumps(payload,ensure_ascii=False,indent=1))
print(len(questions))
