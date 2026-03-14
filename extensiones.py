from supabase import create_client

def inicializar_db():

    cliente = create_client('https://ojpiemcpjicdnkhznazq.supabase.co',
                            'sb_publishable_MoHfWM_VjJbTRna8IIVVWg_TvhcxgOL')

    return cliente