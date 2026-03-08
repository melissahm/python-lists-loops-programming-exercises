def lyrics_generator(lista):
    lyrics=""
    c=0
    for i in lista:
        if i==0:
            lyrics=lyrics+"Boom "
            c=0
        elif i==1:
            lyrics=lyrics+"Drop the bass "
            c=c+1
            if c==3:
                lyrics=lyrics+"!!!Break the bass!!! "
                c=0
    return lyrics
  


# Your code above, nothing to change after this line
print(lyrics_generator([0,0,1,1,0,0,0]))
print(lyrics_generator([0,0,1,1,1,0,0,0]))
print(lyrics_generator([0,0,0]))
print(lyrics_generator([1,0,1]))
print(lyrics_generator([1,1,1]))
