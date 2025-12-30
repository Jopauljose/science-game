class Physics:
    def apply_gravity(obj,floors):
        g=5
        for floor in floors:
            if obj.rect.colliderect(floor.rect):
                if obj.rect.bottom<=floor.rect.bottom-40:
                    obj.rect.bottom=floor.rect.top+1
                    obj.y=obj.rect.y
                    obj.onground=True
                    g=0
                  
                if obj.rect.top>=floor.rect.bottom:
                    obj.rect.top=floor.rect.bottom
                    obj.y=obj.rect.y

        obj.y+=g
        obj.rect.y+=g
        
    