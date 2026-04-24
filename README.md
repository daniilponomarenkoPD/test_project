# INIT PROJECT
Enter to folder where you need to save this project by using command in git bash  
```cd```  
After that this command  
```git@github.com:daniilponomarenkoPD/test_project.git```  
When you are finnaly jump into project in your workspace, you need to create .env file by example from .env.example, by using your numbers  
At the end, you need to launch docker compose, use this command  
```pip install -r requirements.txt ```  
```sudo docker compose up -d```  
After this, use command  
```alembic upgrade head```  
and restart your docker by commands  
```sudo docker compose down```  
```sudo docker compose up -d```  
Finnaly, you can use your url to use this app!  
# Links  
1) GET api/v1/lots - here you get list of active lots  
2) POST api/v1/lots - create new lot  
3) POST api/v1/lots/{lot_id}/bids - bid a higher number to lot  
4) WS api/v1/lots/ws/lots/<uuid> - "sub" to lot and get event when someone post a higher bid  
