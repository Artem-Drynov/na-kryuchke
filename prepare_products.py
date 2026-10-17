"""Build product data without inventing model parameters or editing photos."""
from pathlib import Path
import json,re
root=Path(__file__).parent
records=json.loads((root/'product-photos.json').read_text(encoding='utf-8'))
for r in records:
 r['id']={2:5,5:2}.get(r['id'],r['id'])
 if r['id']==3:r['photos']=r['photos'][1:]+r['photos'][:1]
records.sort(key=lambda r:r['id'])
descriptions={1:'Первое знакомство с берегом начинается со снасти. У этой модели — длина 2,4 м и тест до 28 г. Осталось решить, кому сегодня рассказывать про «вот такую» рыбу.',2:'Катушка Daiwa из серии Fuego LT. Чёрный корпус, настоящее фото и вполне серьёзные планы на выходные. Рыба об этих планах пока не знает.',3:'Колеблющаяся приманка для разговора с хищником. Длина 50 мм, вес 15 г. Дальше всё решают проводка и настроение того, кто под водой.',4:'Двухчастное удилище с тестом 60–150 г. Для тяжёлой оснастки и внушительных планов. Лёгкую приманку сюда не ставим — у неё другой разговор.',5:'Небольшая инерционная катушка EastShark. Простая конструкция для своего способа ловли. Размер 60 мм — сверь его со своим комплектом.',6:'Металлическая приманка длиной 59 мм и весом 21 г. Компактный аргумент для хищника. На случай, если вежливые переговоры не помогли.',7:'Удилище EastShark в исполнении CAMO Gold. Длина 2,4 м, тест 60–150 г. При подборе оснастки сначала смотрим на тест, а потом уже на цвет.',8:'Вращающаяся блесна весом 6 г. Небольшая приманка для заметного движения в воде. Иногда именно такой мелочи и не хватает до поклёвки.'}
items=[]
for r in records:
 id=r['id'];kind=r['type'];title=r['title'];specs={};length=None;weight=None;size='';test=''
 if kind=='rod':
  label='Спиннинг';name={1:'Flamingo Scorpion 802М',4:'EastShark CAMO Orange',7:'EastShark CAMO Gold'}[id]
  m=re.search(r'(\d+[,.]\d+)\s*м\b',title)
  if m:length=float(m.group(1).replace(',','.'))
  else:
   m=re.search(r'(\d{3})\s*см',title)
   if m:length=int(m.group(1))/100
  test='60–150 г' if '60-150' in title else 'до 28 г'
  specs={'Длина':str(length).replace('.',',')+' м','Тест':test,'Конструкция':'Двухчастная'}
  use='Универсальная' if id==1 else 'Тяжёлая оснастка'
 elif kind=='reel':
  label='Катушка';name='Daiwa 23 Fuego LT 4000-CP' if id==2 else 'EastShark 701'
  size='4000-CP' if id==2 else '60 мм'
  specs={'Модель':name,'Тип':'Безынерционная' if id==2 else 'Инерционная','Размер':size}
  use='На хищника' if id==2 else 'Поплавочная ловля'
 else:
  label='Блесна';name={3:'EastShark FOR Pike',6:'EastShark ASP-cast',8:'EastShark Screw 3'}[id]
  weight={3:15,6:21,8:6}[id];size={3:'50 мм',6:'59 мм',8:'№ 3'}[id]
  specs={'Тип':'Вращающаяся' if id==8 else 'Колеблющаяся','Вес':str(weight)+' г','Размер':size,'Исполнение':{3:'136 / латунь',6:'305 / латунь',8:'788 / латунь'}[id]}
  use='Лёгкая ловля' if id==8 else 'На хищника'
 items.append({'id':id,'name':name,'type':kind,'label':label,'price':r['price'],'tag':'РЕАЛЬНАЯ МОДЕЛЬ','length':length,'test':test,'weight':weight,'size':size,'use':use,'desc':descriptions[id],'specs':specs,'variants':[specs.get('Исполнение','Модель на фото')],'photos':r['photos'],'source':r['source'],'sourceTitle':title,'promo':kind=='lure' and r['price']<=500})
p=root/'dist/data.js';old=p.read_text(encoding='utf-8');tail=old[old.index('function fishArt('):]
prefix="""const $=s=>document.querySelector(s);
const money=n=>new Intl.NumberFormat('ru-RU').format(n)+' ₽';
const escapeHTML=s=>String(s).replace(/[&<>\"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',"'":'&#39;'}[c]));
"""
art="""
const fullName=i=>i.label+' '+i.name;
function productArt(i,view=0){const src=i.photos[Math.min(view,i.photos.length-1)];return `<img class="product-photo" src="${src}" alt="${escapeHTML(fullName(i))}${view?' — фото '+(view+1):''}" loading="lazy" decoding="async">`}
"""
p.write_text(prefix+'const items='+json.dumps(items,ensure_ascii=False)+';\n'+art+tail,encoding='utf-8')
print('Prepared eight real products and their photo galleries')
