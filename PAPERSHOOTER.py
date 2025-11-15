import time

x = time.time()
print("""
 (                             (                                    
 )\ )                          )\ )    )               )            
(()/(    )           (   (    (()/( ( /(            ( /(   (   (    
 /(_))( /(  `  )    ))\  )(    /(_)))\())  (    (   )\()) ))\  )(   
(_))  )(_)) /(/(   /((_)(()\  (_)) ((_)\   )\   )\ (_))/ /((_)(()\  
| _ \((_)_ ((_)_\ (_))   ((_) / __|| |(_) ((_) ((_)| |_ (_))   ((_) 
|  _// _` || '_ \)/ -_) | '_| \__ \| ' \ / _ \/ _ \|  _|/ -_) | '_| 
|_|  \__,_|| .__/ \___| |_|   |___/|_||_|\___/\___/ \__|\___| |_|   
           |_|                                                      """)
time.sleep(1)
print("initializing 'os'")
import os
print("initializing 'PAPERSHOOTER'...")
y = time.time()
import mainfolder.main
print(f"this took {y-x}seconds...")