import re

codigo1= "asdafasdfsafasjsjhiciu71[]X:Aajxzñaazwiegbhnfvloasdf"
codigo2= "fqudqoickiqocqc71qscjhnul¨**[okñporbnr178qweqw eqweqweqw eqweqweqweqweqweqweqwe"
codigo3="asdasdoiuachiaciacloq{´pq.,oxzaj9sja}"

if re.search("71", codigo2):
    print("Hemos encontrado el nombre")
else:
    print("No hemos encontrado el nombre")